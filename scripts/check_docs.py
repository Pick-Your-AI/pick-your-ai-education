#!/usr/bin/env python3
"""Check the Markdown and llms.txt files of this repository.

Checks:
- every relative link resolves to a file or folder in the repository;
- every link to this repository on github.com (blob/tree/main) resolves locally;
- every #anchor to a Markdown heading exists in the target file;
- no line has trailing whitespace and no merge-conflict marker is left.

Links to other hosts and other repositories are not fetched.
Uses only the Python standard library. Exit 0 when clean, 1 when not.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import urllib.parse
from collections.abc import Iterable, Iterator
from pathlib import Path

INLINE_DEST = re.compile(
    r"^\(\s*(?:<([^<>\n]+)>|((?:[^()\s]+|\([^()\s]*\))+))(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)"
)
REF_DEF = re.compile(
    r"^ {0,3}\[([^\]]+)\]:\s*(?:<([^<>\n]+)>|(\S+))(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*$"
)
HREF = re.compile(r"""(?:href|src)=["']([^"']+)["']""")
HTML_ANCHOR = re.compile(r"""<a\s+(?:name|id)=["']([^"']+)["']""")
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
LINE_ANCHOR = re.compile(r"^L\d+(?:C\d+)?(?:-L\d+(?:C\d+)?)?$")
CONTAINER_PREFIX = re.compile(r"^(?:\s*(?:>\s*|[-+*]\s+|\d+[.)]\s+))+")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
SETEXT = re.compile(r"^ {0,3}(?:=+|-+)\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
CONFLICT = re.compile(r"^(?:<{7}|>{7})(?: |$)")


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
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("`", "").strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def unfenced_lines(text: str) -> Iterator[tuple[int, str]]:
    """Yield (1-based line number, line) outside fenced code blocks."""
    fence_char = ""
    fence_len = 0
    for number, line in enumerate(text.splitlines(), 1):
        if fence_char:
            if re.match(rf"^\s*{re.escape(fence_char)}{{{fence_len},}}\s*$", line):
                fence_char = ""
                fence_len = 0
            continue
        m = FENCE.match(line)
        if m:
            marker, rest = m.group(1), m.group(2)
            # CommonMark forbids backticks in the info string of a backtick fence.
            if not (marker[0] == "`" and "`" in rest):
                fence_char = marker[0]
                fence_len = len(marker)
                continue
        yield number, line


def strip_inline_code_and_comments(
    lines: Iterable[tuple[int, str]], *, strip_code: bool = True
) -> Iterator[tuple[int, str]]:
    """Strip HTML comments (and optionally inline code spans) from unfenced lines."""
    in_comment = False
    for number, line in lines:
        out: list[str] = []
        i = 0
        n = len(line)
        while i < n:
            if in_comment:
                end = line.find("-->", i)
                if end == -1:
                    i = n
                else:
                    i = end + 3
                    in_comment = False
                continue
            if line.startswith("<!--", i):
                end = line.find("-->", i + 4)
                if end == -1:
                    in_comment = True
                    i = n
                else:
                    i = end + 3
                continue
            if line[i] == "`":
                j = i
                while j < n and line[j] == "`":
                    j += 1
                tick_len = j - i
                close = re.search(rf"(?<!`)`{{{tick_len}}}(?!`)", line[j:])
                if close is not None:
                    span_end = j + close.end()
                    if not strip_code:
                        out.append(line[i:span_end])
                    i = span_end
                    continue
                out.append(line[i:j])
                i = j
                continue
            out.append(line[i])
            i += 1
        yield number, "".join(out)


def _iter_inline_links(line: str) -> Iterator[str]:
    """Yield inline link/image destinations, supporting nested brackets such as badges."""
    i = 0
    n = len(line)
    while i < n:
        if line[i] == "\\":
            i += 2
            continue
        if line[i] != "[":
            i += 1
            continue
        depth = 1
        j = i + 1
        while j < n and depth > 0:
            if line[j] == "\\":
                j += 2
                continue
            if line[j] == "[":
                depth += 1
            elif line[j] == "]":
                depth -= 1
            j += 1
        if depth == 0:
            m = INLINE_DEST.match(line[j:])
            if m:
                yield m.group(1) or m.group(2)
        i += 1


def anchors_from_text(text: str) -> set[str]:
    found: set[str] = set()
    seen: dict[str, int] = {}

    def record(raw_heading: str) -> None:
        base = slug(raw_heading)
        n = seen.get(base, 0)
        seen[base] = n + 1
        found.add(base if n == 0 else f"{base}-{n}")

    prev: tuple[int, str] | None = None
    for number, line in strip_inline_code_and_comments(unfenced_lines(text), strip_code=False):
        for m in HTML_ANCHOR.finditer(line):
            found.add(m.group(1))
        candidate = CONTAINER_PREFIX.sub("", line)
        m = HEADING.match(candidate)
        if m:
            record(m.group(2))
            prev = None
            continue
        if prev is not None and prev[0] == number - 1 and SETEXT.match(candidate):
            record(prev[1])
            prev = None
            continue
        if candidate.strip() and not REF_DEF.match(candidate) and not HTML_ANCHOR.search(candidate):
            prev = (number, candidate.strip())
        else:
            prev = None
    return found


def anchors(path: Path) -> set[str] | None:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    return anchors_from_text(text)


def link_targets(text: str) -> Iterator[tuple[int, str]]:
    for number, stripped in strip_inline_code_and_comments(unfenced_lines(text), strip_code=True):
        ref = REF_DEF.match(stripped)
        if ref:
            yield number, ref.group(2) or ref.group(3)
            continue
        for url in _iter_inline_links(stripped):
            yield number, url
        for m in HREF.finditer(stripped):
            yield number, m.group(1)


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
        rel = target.relative_to(root).as_posix() if target != root else ""
        return (
            rel == ""
            or rel in tracked
            or any(f.startswith(rel.rstrip("/") + "/") for f in files)
        )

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
