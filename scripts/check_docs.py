#!/usr/bin/env python3
"""Check the Markdown and llms.txt files of this repository.

Checks:
- every relative link resolves to a file or folder in the repository;
- every link to this repository on github.com (blob/tree/main) resolves locally;
- every #anchor to a Markdown heading exists in the target file;
- no line has trailing whitespace and no merge-conflict marker is left.

Links, headings and HTML anchors in code or comments do not count, as on GitHub. Headings
written as raw <h2> tags are not seen. Links to other hosts and other repositories are not
fetched. Uses only the Python standard library. Exit 0 when clean, 1 when not.
"""
from __future__ import annotations

import argparse
import html
import re
import subprocess
import sys
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path

SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
LINE_ANCHOR = re.compile(r"^L\d+(?:C\d+)?(?:-L\d+(?:C\d+)?)?$")
CONFLICT = re.compile(r"^(?:<{7}|>{7})(?: |$)")

# How CommonMark (https://spec.commonmark.org/0.31.2/) and GitHub tables tell a real link, heading
# or HTML anchor from one inside a code block, a code span or a comment.
MARKERS = re.compile(r"(?:\d+[.)]|\W)*")  # everything before the first word of a line
QUOTE = re.compile(r" {0,3}> ?")
ITEM = re.compile(r"( {0,3}(?:[-+*]|([0-9]{1,9})[.)]))(?: {1,4}(?=\S)| |$)")
RULE = re.compile(r" {0,3}([-*_])(?: *\1){2,} *$")
HEADING = re.compile(r" {0,3}#{1,6}(?=[ \t]|$)(.*?)(?:[ \t]+#+)?[ \t]*$")
UNDERLINE = re.compile(r" {0,3}(?:=+|-+) *$")
FENCE = re.compile(r" {0,3}(`{3,}(?!.*`)|~{3,})")
DELIMITER_ROW = re.compile(r" {0,3}\|? *:?-+:? *(?:\| *:?-+:? *)*\|? *$")
ATTRIBUTE = r"""\s+[a-z_:][\w.:-]*(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?"""
TAG = rf"<[a-z][a-z0-9-]*(?:{ATTRIBUTE})*\s*/?>|</[a-z][a-z0-9-]*\s*>"
HTML_ENDS = {  # what starts each kind of HTML block, and what ends it
    r"<(?:script|pre|style|textarea)(?:\s|>|$)": r"</(?:script|pre|style|textarea)>",
    r"<!--": r"-->",
    r"<\?": r"\?>",
    r"<![a-z]": r">",
    r"<!\[CDATA\[": r"\]\]>",
    r"</?(?:address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|"
    r"details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame|frameset|h[1-6]|"
    r"head|header|hr|html|iframe|legend|li|link|main|menu|menuitem|nav|noframes|ol|optgroup|"
    r"option|p|param|search|section|summary|table|tbody|td|tfoot|th|thead|title|tr|track|ul)"
    r"(?:\s|/?>|$)": r"^\s*$",
    rf"(?:{TAG})\s*$": r"^\s*$",  # any other tag alone on its line, but not inside a paragraph
}
HTML_BLOCKS = [(re.compile(rf" {{0,3}}(?:{first})", re.A | re.I), re.compile(last, re.I))
               for first, last in HTML_ENDS.items()]
# A link target: <in angle brackets>, or without spaces and with its parentheses in pairs. GitHub
# reads pairs inside pairs up to 32 deep.
CHAR = PAIRS = r"\\\S|[^\s\\()]"
for _ in range(32):
    PAIRS = rf"{CHAR}|\((?:{PAIRS})*\)"
DEST = rf"(?P<dest><(?:\\.|[^\\<>\n])*>|(?!<)(?:{PAIRS})+)"
TITLE = r"""(?:\s+(?:"(?:\\.|[^\\"])*"|'(?:\\.|[^\\'])*'|\((?:\\.|[^\\()])*\)))?"""
LABEL = r"\[((?:\\.|[^\\\[\]])*)\]"
TARGET = re.compile(rf"\(\s*(?:{DEST}{TITLE}\s*)?\)", re.A | re.S)
REFERENCE = re.compile(LABEL, re.S)
# "[label]: target", but not the footnote "[^1]: text".
DEFINITION = re.compile(rf"(?!\[\^|\[\s*\]){LABEL}:\s*{DEST}{TITLE}[ \t]*(?:\n|$)", re.A | re.S)
TOKEN = re.compile(
    r"\\[!-/:-@\[-`{-~]|&#?\w+;"  # an escaped character or an entity
    r"|(?P<ticks>`+)(?:(?!`)(?P<code>.*?)(?<!`)(?P=ticks)(?!`))?"  # code, or stray backticks
    r"|<[a-z][a-z0-9+.-]{1,31}:[^\s<>]*>"  # <https://...>
    rf"|(?P<html>{TAG}|<!--(?:-?>|.*?-->)|<\?.*?\?>|<![a-z][^>]*>|<!\[CDATA\[.*?\]\]>)"
    r"|!?\[|\]", re.A | re.I | re.S)
EMPHASIS = re.compile(r"(?<!\w)(_+)(?=[^\s_])(.*?)(?<=[^\s_])\1(?!\w)", re.S)


def tracked_files(root: Path) -> list[str]:
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    ).stdout
    return [line for line in out.split("\0") if line]


def slug(text: str) -> str:
    """GitHub heading anchor: lower case, drop punctuation, spaces to '-'."""
    return re.sub(r" *\n|[^\w\- ]", "", text.lower()).replace(" ", "-")


class Tags(HTMLParser):
    """Find the link targets and <a> names in raw HTML that starts on the given line."""

    def __init__(self, source: str, line: int) -> None:
        super().__init__()
        self.lineno = line  # the parser's own line counter, which getpos() returns
        self.found: list[tuple[int, str, str]] = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if value and name in ("href", "src"):
                self.found.append((self.getpos()[0], "link", value))
            elif value and tag == "a" and name in ("id", "name"):
                self.found.append((self.getpos()[0], "id", value))


def unescape(text: str) -> str:
    return re.sub(r"\\([!-/:-@\[-`{-~])|&#?\w+;", lambda m: m[1] or html.unescape(m[0]), text)


def address(dest: str) -> str:
    """The URL or path that a DEST stands for."""
    return unescape(dest[1:-1] if dest[0] == "<" else dest)


def fold(label: str) -> str:
    """Labels match without regard to case and spacing."""
    return " ".join(label.split()).casefold()


def cells(row: str) -> list[str]:
    """Split a table row at its pipes; the outer ones are optional and hold no cell."""
    found = [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", row.strip())]
    return found[found[0] == "":len(found) - (found[-1] == "")]


def blocks(text: str) -> list[tuple[str, int, list[str]]]:
    """List (kind, line number, lines) of each paragraph, heading, table cell and HTML block."""
    found: list[tuple[str, int, list[str]]] = []
    containers: list[re.Pattern[str]] = []  # the open quotes and list items: how each goes on
    kind, lines = "", []  # the open block: a paragraph, table, code or html
    width = 0  # the columns of an open table
    end = None  # the pattern that ends open code or html
    empty = -1  # the line of the last list item that starts without text
    for number, line in enumerate(text.split("\n"), 1):
        start = MARKERS.match(line).end()
        rest, depth = line[:start].expandtabs(4) + line[start:], 0
        while depth < len(containers) and (m := containers[depth].match(rest)):
            rest, depth = rest[m.end():], depth + 1
        if empty == number - 1 and not rest.strip():  # that item ends at a second blank line
            depth = min(depth, len(containers) - 1)
        lazy = depth < len(containers)  # the marker or indentation of a container is missing
        if kind in ("code", "html") and not lazy:
            lines.append(rest)
            if end.search(rest):
                kind = ""
            continue
        paragraph = kind == "paragraph"
        while not rest.startswith("    "):  # new quotes and list items
            if m := QUOTE.match(rest):
                container = QUOTE
            elif RULE.match(rest) or not (m := ITEM.match(rest)):
                break
            else:
                blank = not rest[m.end():].strip()
                if paragraph and not lazy and (blank or int(m[2] or 1) != 1):
                    break  # only an item with text and number 1 interrupts a paragraph
                container = re.compile(r" {%d}|\s*$" % max(m.end(), m.end(1) + 1))
                empty = number if blank else -1
            containers[depth:] = [container]
            rest, depth, kind, paragraph = rest[m.end():], depth + 1, "", False
        if not rest.strip():
            kind = ""
        elif rest.startswith("    "):  # indented code, unless it goes on a paragraph
            if paragraph:
                lines.append(rest.lstrip())
            else:
                kind = ""
        elif paragraph and not lazy and UNDERLINE.match(rest):
            found[-1] = ("underlined", *found[-1][1:])
            kind = ""
        elif m := HEADING.match(rest):
            found.append(("heading", number, [m[1].strip()]))
            kind = ""
        elif RULE.match(rest):
            kind = ""
        elif m := FENCE.match(rest):
            kind, lines, end = "code", [], re.compile("^ {0,3}%s{%d,} *$" % (m[1][0], len(m[1])))
        elif ends := [last for first, last in HTML_BLOCKS[:-1 if paragraph and not lazy else None]
                      if first.match(rest)]:
            kind, lines, end = "html", [rest], ends[0]
            found.append((kind, number, lines))
            if end.search(rest):
                kind = ""
        elif kind == "table" and not lazy and (row := cells(rest)):
            found += [("cell", number, [cell]) for cell in row[:width]]
        elif (paragraph and not lazy and DELIMITER_ROW.match(rest)
              and len(cells(lines[-1])) == len(cells(rest))):
            header = cells(lines.pop())
            found += [("cell", number - 1, [cell]) for cell in header]
            kind, width = "table", len(header)
        elif paragraph:
            lines.append(rest.lstrip())
        else:
            kind, lines = "paragraph", [rest.lstrip()]
            found.append((kind, number, lines))
        if not (paragraph and kind == "paragraph"):  # only a paragraph may go on lazily
            del containers[depth:]
    return found


def inline(source: str, number: int, labels: set[str]) -> tuple[list[tuple[int, str, str]], str]:
    """Return the links and <a> names in the text that starts on line number, and its words.

    Markup leaves punctuation in the words, which slug() drops.
    """
    found: list[tuple[int, str, str]] = []
    words: list[str] = []
    openers: list[tuple[str, int, int, int]] = []  # each "[" or "![" that may start a link
    pos = 0
    while m := TOKEN.search(source, pos):
        words.append(source[pos:m.start()])
        pos = m.end()
        if m["html"]:
            found += Tags(m[0], number + source.count("\n", 0, m.start())).found
            words.append("<>")
        elif m["code"]:
            code = m["code"].replace("\n", " ").replace("_", "\0")
            padded = code[0] == code[-1] == " " and code.strip()
            words.append(f"`{code[1:-1] if padded else code}`")
        elif m[0] in ("[", "!["):
            openers.append((m[0], pos, len(found), len(words)))
            words.append("[")
        elif m[0] == "]" and openers:
            words.append("]")
            opener, start, links, shown = openers.pop()
            target = TARGET.match(source, pos)
            label = None if target else REFERENCE.match(source, pos)
            name = label and fold(label[1]) or fold(source[start:m.start()])
            if not opener or not target and name not in labels:
                continue
            pos = (target or label or m).end()
            if opener == "![":  # the alternative text of an image is not visible
                del found[links:], words[shown + 1:]
            else:  # a link cannot hold another one, so the brackets around it start none
                openers = [other if other[0] == "![" else ("", *other[1:]) for other in openers]
            if target and target["dest"]:
                line = number + source.count("\n", 0, target.start("dest"))
                found.append((line, "link", address(target["dest"])))
        else:
            words.append(unescape(m[0]).replace("_", "\0"))
    text = "".join([*words, source[pos:]])
    while EMPHASIS.search(text):
        text = EMPHASIS.sub(r"\2", text)
    return found, text.replace("\0", "_")


def scan(text: str) -> list[tuple[int, str, str]]:
    """List the (line number, kind, value) of each "link" target, <a> "id" and "heading"."""
    found: list[tuple[int, str, str]] = []
    sources, labels = [], set()
    for kind, number, lines in blocks(text):
        source = "\n".join(lines)
        # A paragraph can start with link reference definitions.
        while kind in ("paragraph", "underlined") and (m := DEFINITION.match(source)):
            labels.add(fold(m[1]))
            line = number + source.count("\n", 0, m.start("dest"))
            found.append((line, "link", address(m["dest"])))
            number += m[0].count("\n")
            source = source[m.end():]
        sources.append((kind, number, source.rstrip()))
    for kind, number, source in sources:  # now that all labels are known
        if kind == "html":
            found += Tags(source, number).found
            continue
        links, words = inline(source, number, labels)
        found += links
        if kind in ("heading", "underlined"):
            found.append((number, "heading", words))
    return sorted(found, key=lambda item: item[0])


def anchors_from_text(text: str) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}
    for _, kind, value in scan(text):
        if kind == "id":
            found.add(value.lower())
        elif kind == "heading" and (base := slug(value)):
            n = seen.get(base, 0)
            seen[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
    return found


def anchors(path: Path) -> set[str] | None:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    return anchors_from_text(text)


def link_targets(text: str) -> list[tuple[int, str]]:
    return [(number, value) for number, kind, value in scan(text) if kind == "link"]


def check(root: Path, repo: str) -> list[str]:
    root = root.resolve()
    files = tracked_files(root)
    tracked = set(files)
    own = re.compile(
        r"^https://github\.com/"
        + re.escape(repo)
        + r"/(?:blob|tree)/main/([^?#]*)(?:\?[^#]*)?(#.*)?$",
        re.I,
    )
    errors: list[str] = []
    cache: dict[Path, set[str] | None] = {}

    def exists(target: Path) -> bool:
        if target == root:
            return True
        rel = target.relative_to(root).as_posix()
        # git ls-files still lists paths deleted from the working tree until staged.
        if rel in tracked:
            return target.is_file()
        return any(f.startswith(rel + "/") and (root / f).is_file() for f in files)

    for name in files:
        if not (name.endswith(".md") or name == "llms.txt"):
            continue
        path = root / name
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            errors.append(f"{name}: unreadable file")
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip():
                errors.append(f"{name}:{number}: trailing whitespace")
            if CONFLICT.match(line):
                errors.append(f"{name}:{number}: merge-conflict marker")
        for number, url in link_targets(text):
            fragment = ""
            m = own.match(url)
            if m:
                rel, fragment = m.group(1), (m.group(2) or "")
                target = (root / urllib.parse.unquote(rel)).resolve()
            elif SKIP.match(url):
                continue
            else:
                rel, _, fragment = url.partition("#")
                fragment = "#" + fragment if fragment else ""
                rel = urllib.parse.unquote(rel.split("?")[0])
                if not rel:
                    target = path
                elif rel.startswith("/"):
                    target = (root / rel.lstrip("/")).resolve()
                else:
                    target = (path.parent / rel).resolve()
            try:
                target.relative_to(root)
            except ValueError:
                errors.append(f"{name}:{number}: link leaves the repository: {url}")
                continue
            if not exists(target):
                errors.append(f"{name}:{number}: missing link target: {url}")
                continue
            anchor = urllib.parse.unquote(fragment[1:]) if fragment else ""
            if (
                anchor
                and target.suffix.lower() == ".md"
                and target.is_file()
                and not LINE_ANCHOR.match(anchor)
            ):
                if target not in cache:
                    cache[target] = anchors(target)
                target_anchors = cache[target]
                if target_anchors is not None and anchor.lower() not in target_anchors:
                    errors.append(f"{name}:{number}: missing heading anchor: {url}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=".", type=Path)
    parser.add_argument(
        "--repo", required=True, help="owner/name of this repository on github.com"
    )
    args = parser.parse_args(argv)
    errors = check(args.root, args.repo)
    for line in errors:
        print(line)
    print(f"{len(errors)} problem(s)", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
