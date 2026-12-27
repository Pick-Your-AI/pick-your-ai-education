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
REF_DEF_HEADER = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*$")
REF_DEF_DEST = re.compile(
    r"^\s*(?:<([^<>\n]+)>|(\S+))(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*$"
)
HREF = re.compile(r"""(?:href|src)=["']([^"']+)["']""")
HTML_ANCHOR_TAG = re.compile(
    r"""<a(?:\s+[a-zA-Z_:][a-zA-Z0-9_.:-]*(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)+\s*/?>""",
    re.I,
)
HTML_ANCHOR_CLOSE = re.compile(r"</a\s*>", re.I)
HTML_ATTR = re.compile(
    r"""\s+([a-zA-Z_:][a-zA-Z0-9_.:-]*)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+)))?"""
)
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
LINE_ANCHOR = re.compile(r"^L\d+(?:C\d+)?(?:-L\d+(?:C\d+)?)?$")
CONTAINER_PREFIX = re.compile(r"^(?:\s*(?:>\s*|[-+*]\s+|\d+[.)]\s+))+")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
SETEXT = re.compile(r"^ {0,3}(?:=+|-+)\s*$")
THEMATIC_BREAK = re.compile(r"^ {0,3}(?:(?:\*[ \t]*){3,}|(?:-[ \t]*){3,}|(?:_[ \t]*){3,})$")
HTML_BLOCK_START = re.compile(
    r"^ {0,3}<(?:!--|\?|![A-Z]|!\[CDATA\[|/?(?:address|article|aside|base|basefont|blockquote|body|"
    r"caption|center|col|colgroup|dd|details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|"
    r"form|frame|frameset|h[1-6]|head|header|hr|html|iframe|legend|li|link|main|menu|menuitem|nav|"
    r"noframes|ol|optgroup|option|p|param|search|section|summary|table|tbody|td|tfoot|th|thead|"
    r"title|tr|track|ul)(?:[\s/>]|$))",
    re.I,
)
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
LIST_MARKER = re.compile(r"^([-+*]|\d{1,9}[.)])([ \t]+|$)")
LIST_LINE = re.compile(r"^\s*(?:[-+*]|\d{1,9}[.)])(?:[ \t]+|$)")
QUOTE_PREFIX = re.compile(r"^ {0,3}>[ \t]?(.*)$")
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


def _advance_cols(cols: int, ch: str) -> int:
    return cols + (4 - (cols % 4)) if ch == "\t" else cols + 1


def _leading_indent(line: str) -> tuple[int, int]:
    cols = 0
    for idx, ch in enumerate(line):
        if ch in (" ", "\t"):
            cols = _advance_cols(cols, ch)
        else:
            return cols, idx
    return cols, len(line)


def _opens_fence(line: str) -> tuple[str, int] | None:
    m = FENCE.match(line)
    if not m:
        return None
    marker, rest = m.group(1), m.group(2)
    # CommonMark forbids backticks in the info string of a backtick fence.
    if marker[0] == "`" and "`" in rest:
        return None
    return marker[0], len(marker)


def _interrupts_paragraph(line: str, cols: int, content: str) -> bool:
    if cols <= 3 and (
        _opens_fence(line) is not None
        or HEADING.match(line)
        or SETEXT.match(line)
        or THEMATIC_BREAK.match(line)
        or HTML_BLOCK_START.match(line)
        or content.startswith(">")
    ):
        return True
    return cols <= 3 and bool(LIST_MARKER.match(content))


def unfenced_lines(text: str) -> Iterator[tuple[int, str]]:
    """Yield (1-based line number, line) outside fenced and indented code blocks."""
    fence_char = ""
    fence_len = 0
    in_indented_code = False
    allow_indented_code = True
    in_paragraph = False
    list_stack: list[tuple[int, int]] = []
    for number, line in enumerate(text.splitlines(), 1):
        if fence_char:
            if re.match(rf"^\s*{re.escape(fence_char)}{{{fence_len},}}\s*$", line):
                fence_char = ""
                fence_len = 0
                allow_indented_code = True
                in_paragraph = False
            continue
        cols, idx = _leading_indent(line)
        if idx == len(line):
            allow_indented_code = True
            in_paragraph = False
            if not in_indented_code:
                yield number, line
            continue
        content = line[idx:]
        active_list_indent = list_stack[-1][1] if list_stack else 0
        if cols < active_list_indent:
            if not (in_paragraph and not _interrupts_paragraph(line, cols, content)):
                while list_stack and cols < list_stack[-1][1]:
                    list_stack.pop()
                active_list_indent = list_stack[-1][1] if list_stack else 0
        if cols >= active_list_indent + 4:
            if in_indented_code or allow_indented_code:
                in_indented_code = True
                allow_indented_code = False
                in_paragraph = False
                continue
        else:
            in_indented_code = False
            opened = _opens_fence(line)
            if opened is not None:
                fence_char, fence_len = opened
                allow_indented_code = False
                in_paragraph = False
                continue
        if cols < active_list_indent + 4 and LIST_MARKER.match(content):
            lm = LIST_MARKER.match(content)
            assert lm is not None
            marker, spaces = lm.group(1), lm.group(2)
            after_marker_cols = cols + len(marker)
            end_cols = after_marker_cols
            for ch in spaces:
                end_cols = _advance_cols(end_cols, ch)
            space_width = end_cols - after_marker_cols
            is_empty_item = idx + len(marker) + len(spaces) == len(line)
            content_indent = after_marker_cols + (
                1 if is_empty_item or space_width >= 5 else space_width
            )
            list_stack.append((cols, content_indent))
            allow_indented_code = False
            in_paragraph = not is_empty_item
        elif cols < active_list_indent + 4 and HEADING.match(content):
            allow_indented_code = True
            in_paragraph = False
        elif cols < active_list_indent + 4 and (
            THEMATIC_BREAK.match(content) or SETEXT.match(content)
        ):
            allow_indented_code = True
            in_paragraph = False
        elif cols < active_list_indent + 4 and (
            HTML_BLOCK_START.match(content) or content.startswith(">")
        ):
            allow_indented_code = False
            in_paragraph = False
        else:
            allow_indented_code = False
            in_paragraph = True
        yield number, line


def _strip_paragraph(
    para: list[tuple[int, str]],
    *,
    in_comment: bool,
    strip_code: bool,
    mask_code: bool = False,
) -> tuple[list[tuple[int, str]], bool]:
    text = "\n".join(line for _, line in para)
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        if in_comment:
            end = text.find("-->", i)
            if end == -1:
                out.append("\n" * text[i:].count("\n"))
                i = n
            else:
                out.append("\n" * text[i : end + 3].count("\n"))
                i = end + 3
                in_comment = False
            continue
        if text.startswith("<!--", i):
            end = text.find("-->", i + 4)
            if end == -1:
                in_comment = True
                out.append("\n" * text[i:].count("\n"))
                i = n
            else:
                out.append("\n" * text[i : end + 3].count("\n"))
                i = end + 3
            continue
        if text[i] == "\\" and i + 1 < n and text[i + 1] != "\n":
            out.append(text[i : i + 2])
            i += 2
            continue
        if text[i] == "`":
            j = i
            while j < n and text[j] == "`":
                j += 1
            tick_len = j - i
            close = re.search(rf"(?<!`)`{{{tick_len}}}(?!`)", text[j:])
            if close is not None:
                span_end = j + close.end()
                span = text[i:span_end]
                if mask_code:
                    out.append(re.sub(r"[^\n]", "`", span))
                elif strip_code:
                    out.append("\n" * span.count("\n"))
                else:
                    out.append(span)
                i = span_end
                continue
            out.append(text[i:j])
            i = j
            continue
        out.append(text[i])
        i += 1
    stripped_lines = "".join(out).split("\n")
    return [(num, stripped_lines[k]) for k, (num, _) in enumerate(para)], in_comment


def _strip_quote_prefix(line: str) -> tuple[int, str]:
    depth = 0
    rest = line
    while True:
        m = QUOTE_PREFIX.match(rest)
        if not m:
            return depth, rest
        depth += 1
        rest = m.group(1)


def strip_inline_code_and_comments(
    lines: Iterable[tuple[int, str]],
    *,
    strip_code: bool = True,
    mask_code: bool = False,
) -> Iterator[tuple[int, str]]:
    """Strip HTML comments and inline code spans (bounded by paragraphs and blocks)."""
    in_comment = False
    para: list[tuple[int, str]] = []
    prev_number: int | None = None
    prev_quote_depth: int | None = None
    for number, line in lines:
        if not line.strip():
            if para:
                stripped, in_comment = _strip_paragraph(
                    para,
                    in_comment=in_comment,
                    strip_code=strip_code,
                    mask_code=mask_code,
                )
                yield from stripped
                para = []
            yield number, ""
            prev_number = number
            prev_quote_depth = None
            continue
        quote_depth, inner = _strip_quote_prefix(line)
        if not inner.strip():
            if para:
                stripped, in_comment = _strip_paragraph(
                    para,
                    in_comment=in_comment,
                    strip_code=strip_code,
                    mask_code=mask_code,
                )
                yield from stripped
                para = []
            stripped, in_comment = _strip_paragraph(
                [(number, line)],
                in_comment=in_comment,
                strip_code=strip_code,
                mask_code=mask_code,
            )
            yield from stripped
            prev_number = number
            prev_quote_depth = quote_depth
            continue
        gap = prev_number is not None and number != prev_number + 1
        quote_entered = prev_quote_depth is not None and quote_depth > prev_quote_depth
        is_standalone = bool(
            HEADING.match(inner)
            or SETEXT.match(inner)
            or THEMATIC_BREAK.match(inner)
            or HTML_BLOCK_START.match(inner)
        )
        is_block_start = bool(
            LIST_LINE.match(inner) or REF_DEF.match(inner) or REF_DEF_HEADER.match(inner)
        )
        if para and (gap or quote_entered or is_standalone or is_block_start):
            stripped, in_comment = _strip_paragraph(
                para,
                in_comment=in_comment,
                strip_code=strip_code,
                mask_code=mask_code,
            )
            yield from stripped
            para = []
        if is_standalone:
            stripped, in_comment = _strip_paragraph(
                [(number, line)],
                in_comment=in_comment,
                strip_code=strip_code,
                mask_code=mask_code,
            )
            yield from stripped
            prev_number = number
            prev_quote_depth = quote_depth
            continue
        para.append((number, line))
        prev_number = number
        prev_quote_depth = quote_depth
    if para:
        stripped, _ = _strip_paragraph(
            para,
            in_comment=in_comment,
            strip_code=strip_code,
            mask_code=mask_code,
        )
        yield from stripped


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


def _is_backslash_escaped(text: str, pos: int) -> bool:
    backslashes = 0
    i = pos - 1
    while i >= 0 and text[i] == "\\":
        backslashes += 1
        i -= 1
    return backslashes % 2 == 1


def _strip_spans(text: str, spans: list[tuple[int, int]], offset: int = 0) -> str:
    if not spans:
        return text
    parts: list[str] = []
    cursor = 0
    limit = len(text)
    for start, end in sorted(spans):
        rel_start = max(0, min(limit, start - offset))
        rel_end = max(0, min(limit, end - offset))
        if rel_start > cursor:
            parts.append(text[cursor:rel_start])
        if rel_end > cursor:
            cursor = rel_end
    if cursor < limit:
        parts.append(text[cursor:])
    return "".join(parts)


def _html_anchors_in_chunk(
    chunk: list[tuple[int, int, str]],
) -> tuple[set[str], dict[int, list[tuple[int, int]]]]:
    anchors_found: set[str] = set()
    anchor_spans: dict[int, list[tuple[int, int]]] = {}
    chunk_text = "\n".join(text for _, _, text in chunk)
    line_starts: list[int] = []
    offset = 0
    for _, _, text in chunk:
        line_starts.append(offset)
        offset += len(text) + 1
    for match in HTML_ANCHOR_TAG.finditer(chunk_text):
        if _is_backslash_escaped(chunk_text, match.start()):
            continue
        raw_tag = match.group(0)
        attr_body = raw_tag[2:-2] if raw_tag.endswith("/>") else raw_tag[2:-1]
        tag_anchors: list[str] = []
        for attr in HTML_ATTR.finditer(attr_body):
            if attr.group(1).lower() not in ("id", "name"):
                continue
            value = (
                attr.group(2)
                if attr.group(2) is not None
                else (attr.group(3) if attr.group(3) is not None else attr.group(4))
            )
            if value and value.strip():
                tag_anchors.append(value.lower())
        if tag_anchors:
            anchors_found.update(tag_anchors)
            start_idx = chunk_text.count("\n", 0, match.start())
            end_idx = chunk_text.count("\n", 0, match.end())
            for idx in range(start_idx, end_idx + 1):
                number, prefix_len, line_text = chunk[idx]
                line_start = line_starts[idx]
                span_start = max(0, match.start() - line_start)
                span_end = min(len(line_text), match.end() - line_start)
                if span_start < span_end:
                    anchor_spans.setdefault(number, []).append(
                        (prefix_len + span_start, prefix_len + span_end)
                    )
    return anchors_found, anchor_spans


def _extract_html_anchors(
    lines: Iterable[tuple[int, str, str]],
) -> tuple[set[str], dict[int, list[tuple[int, int]]]]:
    anchors_found: set[str] = set()
    anchor_spans: dict[int, list[tuple[int, int]]] = {}
    chunk: list[tuple[int, int, str]] = []
    prev_number: int | None = None
    prev_quote_depth: int | None = None

    def flush(items: list[tuple[int, int, str]]) -> None:
        if not items:
            return
        found_chunk, spans_chunk = _html_anchors_in_chunk(items)
        anchors_found.update(found_chunk)
        for line_num, spans in spans_chunk.items():
            anchor_spans.setdefault(line_num, []).extend(spans)

    for number, raw_line, masked_line in lines:
        if not raw_line.strip():
            flush(chunk)
            chunk = []
            prev_number = number
            prev_quote_depth = None
            continue
        quote_depth, inner = _strip_quote_prefix(raw_line)
        if not inner.strip():
            flush(chunk)
            chunk = []
            prev_number = number
            prev_quote_depth = quote_depth
            continue
        prefix_len = len(raw_line) - len(inner)
        masked_inner = masked_line[prefix_len:]
        gap = prev_number is not None and number != prev_number + 1
        quote_entered = prev_quote_depth is not None and quote_depth > prev_quote_depth
        is_standalone = bool(
            HEADING.match(inner)
            or SETEXT.match(inner)
            or THEMATIC_BREAK.match(inner)
        )
        is_block_start = bool(
            LIST_LINE.match(inner)
            or REF_DEF.match(inner)
            or REF_DEF_HEADER.match(inner)
        )
        if chunk and (gap or quote_entered or is_standalone or is_block_start):
            flush(chunk)
            chunk = []
        if is_standalone:
            flush([(number, prefix_len, masked_inner)])
            prev_number = number
            prev_quote_depth = quote_depth
            continue
        chunk.append((number, prefix_len, masked_inner))
        prev_number = number
        prev_quote_depth = quote_depth
    flush(chunk)
    return anchors_found, anchor_spans


def anchors_from_text(text: str) -> set[str]:
    unfenced = list(unfenced_lines(text))
    raw_lines = list(strip_inline_code_and_comments(unfenced, strip_code=False))
    masked_lines = list(
        strip_inline_code_and_comments(unfenced, strip_code=False, mask_code=True)
    )
    found, anchor_spans = _extract_html_anchors(
        (number, raw_line, masked_line)
        for (number, raw_line), (_, masked_line) in zip(raw_lines, masked_lines)
    )
    seen: dict[str, int] = {}

    def record(raw_heading: str) -> None:
        base = slug(raw_heading)
        if not base:
            return
        n = seen.get(base, 0)
        seen[base] = n + 1
        found.add(base if n == 0 else f"{base}-{n}")

    prev: tuple[int, str] | None = None
    for (number, line), (_, masked_line) in zip(raw_lines, masked_lines):
        prefix_match = CONTAINER_PREFIX.match(line)
        prefix_end = prefix_match.end() if prefix_match else 0
        candidate = line[prefix_end:]
        line_spans = anchor_spans.get(number)
        m = HEADING.match(candidate)
        if m:
            heading_text = m.group(2)
            if line_spans:
                heading_text = _strip_spans(
                    heading_text, line_spans, offset=prefix_end + m.start(2)
                )
            record(heading_text)
            prev = None
            continue
        if prev is not None and prev[0] == number - 1 and SETEXT.match(candidate):
            record(prev[1])
            prev = None
            continue
        if (
            candidate.strip()
            and not REF_DEF.match(candidate)
            and not REF_DEF_HEADER.match(candidate)
        ):
            heading_candidate = candidate
            if line_spans:
                strip_ranges = list(line_spans)
                for close_match in HTML_ANCHOR_CLOSE.finditer(masked_line):
                    if not _is_backslash_escaped(masked_line, close_match.start()):
                        strip_ranges.append((close_match.start(), close_match.end()))
                heading_candidate = _strip_spans(
                    candidate, strip_ranges, offset=prefix_end
                )
            if heading_candidate.strip():
                prev = (number, heading_candidate.strip())
            else:
                prev = None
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
    pending_ref = False
    prev_number: int | None = None
    for number, stripped in strip_inline_code_and_comments(unfenced_lines(text), strip_code=True):
        if pending_ref:
            pending_ref = False
            if (
                prev_number is not None
                and number == prev_number + 1
                and stripped.strip()
                and not REF_DEF.match(stripped)
                and not REF_DEF_HEADER.match(stripped)
            ):
                dest = REF_DEF_DEST.match(stripped)
                if dest:
                    yield number, dest.group(1) or dest.group(2)
                    prev_number = number
                    continue
        ref = REF_DEF.match(stripped)
        if ref:
            yield number, ref.group(2) or ref.group(3)
            prev_number = number
            continue
        if REF_DEF_HEADER.match(stripped):
            pending_ref = True
            prev_number = number
            continue
        for url in _iter_inline_links(stripped):
            yield number, url
        for m in HREF.finditer(stripped):
            yield number, m.group(1)
        prev_number = number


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
