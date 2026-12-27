"""Tests for scripts/check_docs.py. Run: python -m unittest discover -s tests"""
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_docs  # noqa: E402

REPO = "Pick-Your-AI/pick-your-ai-education"


def make_repo(files):
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "-A"], check=True)
    return tmp, root


class CheckDocsTests(unittest.TestCase):
    def run_check(self, files):
        tmp, root = make_repo(files)
        self.addCleanup(tmp.cleanup)
        return check_docs.check(root, REPO)

    def test_clean_repository_passes(self):
        errors = self.run_check({
            "README.md": "# Title\n\nSee [guide](docs/guide.md#first-step) and [top](#title).\n",
            "docs/guide.md": "## First step\n\nBack to [README](../README.md).\n",
        })
        self.assertEqual(errors, [])

    def test_missing_relative_target_fails(self):
        errors = self.run_check({"README.md": "[gone](docs/missing.md)\n"})
        self.assertEqual(errors, ["README.md:1: missing link target: docs/missing.md"])

    def test_untracked_file_does_not_count(self):
        tmp, root = make_repo({"README.md": "[later](later.md)\n"})
        self.addCleanup(tmp.cleanup)
        (root / "later.md").write_text("# Later\n", encoding="utf-8")
        self.assertEqual(check_docs.check(root, REPO),
                         ["README.md:1: missing link target: later.md"])

    def test_unstaged_asset_deletion_breaks_relative_and_own_links(self):
        url = f"https://github.com/{REPO}/blob/main/docs/images/banner.png"
        tmp, root = make_repo({
            "README.md": '<img src="docs/images/banner.png">\n',
            "llms.txt": f"[Banner]({url})\n",
            "docs/images/banner.png": "banner",
        })
        self.addCleanup(tmp.cleanup)
        self.assertEqual(check_docs.check(root, REPO), [])
        (root / "docs/images/banner.png").unlink()
        self.assertEqual(check_docs.check(root, REPO), [
            "README.md:1: missing link target: docs/images/banner.png",
            f"llms.txt:1: missing link target: {url}",
        ])

    def test_folder_link_needs_a_tracked_file_still_on_disk(self):
        tmp, root = make_repo({
            "README.md": "[Docs](docs/)\n",
            "docs/images/banner.png": "banner",
            "docs/images/card.svg": "card",
        })
        self.addCleanup(tmp.cleanup)
        (root / "docs/images/banner.png").unlink()
        self.assertEqual(check_docs.check(root, REPO), [])
        (root / "docs/preview.txt").write_text("local preview", encoding="utf-8")
        (root / "docs/images/card.svg").unlink()
        self.assertEqual(check_docs.check(root, REPO), ["README.md:1: missing link target: docs/"])

    def test_missing_heading_anchor_fails(self):
        errors = self.run_check({
            "README.md": "[x](guide.md#old-name)\n",
            "guide.md": "## New name\n",
        })
        self.assertEqual(errors, ["README.md:1: missing heading anchor: guide.md#old-name"])

    def test_anchor_slug_rules(self):
        errors = self.run_check({
            "README.md": ("[a](g.md#plan--2026-10-18) [b](g.md#issue-2-pilot) "
                          "[c](g.md#notes-1) [d](g.md#L3-L5) [e](g.md#custom)\n"),
            "g.md": ("## Plan — 2026-10-18\n## Issue #2: `pilot`\n## Notes\n"
                     "## Notes\n<a id=\"custom\"></a>\n```\n## not a heading\n```\n"),
        })
        self.assertEqual(errors, [])

    def test_own_github_link_resolves_locally(self):
        errors = self.run_check({
            "llms.txt": (f"- [ok](https://github.com/{REPO}/blob/main/README.md)\n"
                         f"- [bad](https://github.com/{REPO}/blob/main/NOPE.md)\n"
                         "- [other](https://github.com/Pick-Your-AI/other/blob/main/NOPE.md)\n"),
            "README.md": "# Readme\n",
        })
        self.assertEqual(errors, [f"llms.txt:2: missing link target: https://github.com/{REPO}/blob/main/NOPE.md"])

    def test_links_in_code_are_ignored(self):
        errors = self.run_check({
            "README.md": "`[x](nope.md)`\n\n```\n[y](nope.md)\n```\n",
        })
        self.assertEqual(errors, [])

    def test_whitespace_and_conflict_markers_fail(self):
        errors = self.run_check({"README.md": "text  \n<<<<<<< HEAD\n"})
        self.assertEqual(errors, ["README.md:1: trailing whitespace",
                                  "README.md:2: merge-conflict marker"])

    def test_angle_bracket_target_with_space_is_checked(self):
        errors = self.run_check({
            "README.md": "[ok](<docs/my guide.md>) [bad](<docs/no such.md>)\n",
            "docs/my guide.md": "# Guide\n",
        })
        self.assertEqual(errors, ["README.md:1: missing link target: docs/no such.md"])

    def test_indented_fence_in_list_is_ignored(self):
        errors = self.run_check({
            "README.md": "- step\n\n    ```\n    [x](nope.md)\n    ```\n",
        })
        self.assertEqual(errors, [])

    def test_link_outside_repository_fails(self):
        errors = self.run_check({"README.md": "[up](../outside.md)\n"})
        self.assertEqual(errors, ["README.md:1: link leaves the repository: ../outside.md"])

    def test_nested_badge_and_reference_links_are_checked(self):
        errors = self.run_check({
            "README.md": (
                "[![ok](badge.svg)](docs/guide.md)\n"
                "[![bad](badge.svg)](docs/missing.md)\n"
                "See [ref ok][good] and [ref bad][bad].\n\n"
                "[good]: docs/guide.md#guide\n"
                "[bad]: docs/nope.md\n"
            ),
            "badge.svg": "<svg/>\n",
            "docs/guide.md": "# Guide\n",
        })
        self.assertEqual(errors, [
            "README.md:2: missing link target: docs/missing.md",
            "README.md:6: missing link target: docs/nope.md",
        ])

    def test_blockquote_list_and_setext_headings_generate_anchors(self):
        errors = self.run_check({
            "README.md": (
                "[q](g.md#quoted) [l](g.md#listed) "
                "[s1](g.md#setext-one) [s2](g.md#setext-two)\n"
            ),
            "g.md": (
                "> ## Quoted\n\n"
                "- # Listed\n\n"
                "Setext One\n"
                "=====\n\n"
                "Setext Two\n"
                "-----\n\n"
                "---\n"
            ),
        })
        self.assertEqual(errors, [])

    def test_fences_match_character_and_length(self):
        errors = self.run_check({
            "README.md": (
                "````markdown\n"
                "```\n"
                "[nested](nope.md)\n"
                "```\n"
                "~~~\n"
                "[tilde](nope.md)\n"
                "~~~~\n"
                "````\n"
                "[after](missing.md)\n"
            ),
        })
        self.assertEqual(errors, ["README.md:9: missing link target: missing.md"])

    def test_non_ascii_tracked_filenames_are_checked(self):
        tmp, root = make_repo({
            "README.md": "[café](docs/caf%C3%A9.md#caf%C3%A9)\n",
            "docs/café.md": "# Café\n\n[broken](missing.md)\n",
        })
        self.addCleanup(tmp.cleanup)
        subprocess.run(
            ["git", "-C", str(root), "config", "core.quotepath", "true"],
            check=True,
        )
        self.assertEqual(
            check_docs.check(root, REPO),
            ["docs/café.md:3: missing link target: missing.md"],
        )

    def test_multi_backtick_inline_code_and_html_comments_are_ignored(self):
        errors = self.run_check({
            "README.md": (
                "`` `[x](nope.md)` `` and ```[y](nope.md)```\n"
                "<!-- [comment](old.md) -->\n"
                "<!--\n[multiline](old.md)\n<a id=\"hidden\"></a>\n-->\n"
                "[missing hidden](#hidden)\n"
            ),
        })
        self.assertEqual(errors, ["README.md:7: missing heading anchor: #hidden"])

    def test_unreadable_and_missing_tracked_files_report_cleanly(self):
        tmp, root = make_repo({
            "README.md": "[binary](docs/bin.md)\n",
            "docs/missing.md": "# Gone\n",
            "docs/bin.md": "# Binary\n",
        })
        self.addCleanup(tmp.cleanup)
        (root / "docs/missing.md").unlink()
        (root / "docs/bin.md").write_bytes(b"\xff\xfe\x00\x80")
        errors = check_docs.check(root, REPO)
        self.assertEqual(errors, [
            "docs/bin.md: unreadable file",
            "docs/missing.md: unreadable file",
        ])

    def test_main_cli_exit_codes_and_output(self):
        tmp_ok, root_ok = make_repo({"README.md": "# OK\n"})
        self.addCleanup(tmp_ok.cleanup)
        out_ok, err_ok = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out_ok), contextlib.redirect_stderr(err_ok):
            rc_ok = check_docs.main(["--root", str(root_ok), "--repo", REPO])
        self.assertEqual(rc_ok, 0)
        self.assertEqual(out_ok.getvalue(), "")
        self.assertEqual(err_ok.getvalue().strip(), "0 problem(s)")

        tmp_bad, root_bad = make_repo({"README.md": "[bad](nope.md)\n"})
        self.addCleanup(tmp_bad.cleanup)
        out_bad, err_bad = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out_bad), contextlib.redirect_stderr(err_bad):
            rc_bad = check_docs.main(["--root", str(root_bad), "--repo", REPO])
        self.assertEqual(rc_bad, 1)
        self.assertIn("README.md:1: missing link target: nope.md", out_bad.getvalue())
        self.assertEqual(err_bad.getvalue().strip(), "1 problem(s)")

    def test_indented_code_blocks_are_ignored_while_list_continuations_are_checked(self):
        errors = self.run_check({
            "README.md": (
                "    [start-of-file](nope.md)\n\n"
                "Intro paragraph.\n\n"
                "    [four-spaces](nope.md)\n\n"
                "    [still-code](nope.md)\n\n"
                "\t[tab-indented](nope.md)\n\n"
                "- list item\n\n"
                "    [list-continuation](missing-in-list.md)\n\n"
                "Paragraph without blank line\n"
                "    [para-continuation](missing-in-para.md)\n"
            ),
        })
        self.assertEqual(errors, [
            "README.md:13: missing link target: missing-in-list.md",
            "README.md:16: missing link target: missing-in-para.md",
        ])

    def test_multiline_inline_code_spans_and_unclosed_backtick_isolation(self):
        errors = self.run_check({
            "README.md": (
                "See `literal multiline\n"
                "[ignored](nope.md)\n"
                "span` and ``nested `tick`\n"
                "[also-ignored](nope.md)`` plus [caught-same-para](missing-1.md).\n\n"
                "Unclosed `backtick in paragraph one.\n\n"
                "Paragraph two still checked `and` [caught-next-para](missing-2.md).\n\n"
                "Unclosed `before fence\n"
                "```\n"
                "[fenced](nope.md)\n"
                "```\n"
                "After fence `closed` [caught-after-fence](missing-3.md).\n"
            ),
        })
        self.assertEqual(errors, [
            "README.md:4: missing link target: missing-1.md",
            "README.md:8: missing link target: missing-2.md",
            "README.md:14: missing link target: missing-3.md",
        ])

    def test_lazy_list_continuation_preserves_item_for_indented_followup(self):
        errors = self.run_check({
            "README.md": (
                "- Install the package.\n"
                "Then run the installer.\n\n"
                "    - On macOS use [Homebrew](missing-bullet.md).\n\n"
                "1. Install the package.\n"
                "Then run the installer.\n\n"
                "    After that, verify with [the checker](missing-ordered.md).\n"
            ),
        })
        self.assertEqual(errors, [
            "README.md:4: missing link target: missing-bullet.md",
            "README.md:9: missing link target: missing-ordered.md",
        ])

    def test_inline_code_span_stops_at_markdown_block_boundaries(self):
        errors = self.run_check({
            "README.md": (
                "Unclosed `\n"
                "# Heading\n"
                "[example](missing-heading.md) `\n\n"
                "Unclosed `\n"
                "- [item](missing-list.md) `\n\n"
                "Unclosed `\n"
                "---\n"
                "[after-hr](missing-hr.md) `\n\n"
                "Unclosed `\n"
                "> [quoted](missing-quote.md) `\n"
            ),
        })
        self.assertEqual(errors, [
            "README.md:3: missing link target: missing-heading.md",
            "README.md:6: missing link target: missing-list.md",
            "README.md:10: missing link target: missing-hr.md",
            "README.md:13: missing link target: missing-quote.md",
        ])

    def test_multiline_reference_definitions_are_checked(self):
        errors = self.run_check({
            "README.md": (
                "Read [ok], [spaced], [learn], and [deep].\n\n"
                "[ok]:\n"
                "  docs/guide.md#guide\n"
                "[spaced]:\n"
                "  <docs/my guide.md>\n"
                "[learn]:\n"
                "  missing.md\n"
                "[deep]:\n"
                "    deep-missing.md\n"
            ),
            "docs/guide.md": "# Guide\n",
            "docs/my guide.md": "# My Guide\n",
        })
        self.assertEqual(errors, [
            "README.md:8: missing link target: missing.md",
            "README.md:10: missing link target: deep-missing.md",
        ])

    def test_blockquote_lazy_continuation_preserves_multiline_inline_code(self):
        readme = "> Install with `brew\ninstall` it, see [docs](missing.md), then run `check`.\n"

        tmp_bad, root_bad = make_repo({"README.md": readme})
        self.addCleanup(tmp_bad.cleanup)
        out_bad, err_bad = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out_bad), contextlib.redirect_stderr(err_bad):
            rc_bad = check_docs.main(["--root", str(root_bad), "--repo", REPO])
        self.assertEqual(rc_bad, 1)
        self.assertEqual(out_bad.getvalue().splitlines(), ["README.md:2: missing link target: missing.md"])
        self.assertEqual(err_bad.getvalue().strip(), "1 problem(s)")

        tmp_ok, root_ok = make_repo({"README.md": readme, "missing.md": "# Docs\n"})
        self.addCleanup(tmp_ok.cleanup)
        out_ok, err_ok = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out_ok), contextlib.redirect_stderr(err_ok):
            rc_ok = check_docs.main(["--root", str(root_ok), "--repo", REPO])
        self.assertEqual(rc_ok, 0)
        self.assertEqual(out_ok.getvalue(), "")
        self.assertEqual(err_ok.getvalue().strip(), "0 problem(s)")

    def test_html_anchor_case_insensitive_lookup_and_tag_variants(self):
        errors = self.run_check({
            "README.md": (
                '<a id="Section-A"></a>\n'
                '<a name="Overview"></a>\n'
                '<A ID="Upper-Tag"></A>\n'
                "<a Name='Single-Quote'></a>\n"
                '<a class="anchor" data-id="Wrong-Attr" id = "Extra-Attr"></a>\n'
                '<a title="1 > 0" id="After-Gt" name="Dual-Name"></a>\n'
                r'\\<a id="After-Backslash"></a>' "\n\n"
                "[exact](#Section-A) [lower](#section-a) [upper](#OVERVIEW) "
                "[tag](#Upper-Tag) [single](#Single-Quote) [extra](#Extra-Attr) "
                "[gt](#After-Gt) [dual](#Dual-Name) [bs](#After-Backslash) "
                "[cross](guide.md#Guide-Part)\n"
                "[bad-attr](#Wrong-Attr)\n"
            ),
            "guide.md": '<a id="Guide-Part"></a>\n',
        })
        self.assertEqual(errors, ["README.md:10: missing heading anchor: #Wrong-Attr"])
        self.assertEqual(
            check_docs.anchors_from_text(
                r'\<a id="Odd-One"></a>' "\n"
                r'\\<a id="Even-Two"></a>' "\n"
                r'\\\<a id="Odd-Three"></a>' "\n"
                r'\\\\<a id="Even-Four"></a>' "\n"
            ),
            {"even-two", "even-four"},
        )

    def test_setext_headings_with_named_html_anchors(self):
        errors = self.run_check({
            "README.md": (
                '<a class="anchor" id="x"></a>Section Title\n'
                "===\n\n"
                '<A ID="y"></A>Upper Title\n'
                "---\n\n"
                '<a title="1 > 0" id="gt"></a>Greater Title\n'
                "===\n\n"
                '<a id="code-head"></a>`pilot`\n'
                "===\n\n"
                "<a\n"
                '  id="multi-setext"></a>Multiline Title\n'
                "===\n\n"
                '> <a id="quoted-setext"></a>Quoted Title\n'
                "> ---\n\n"
                '<a id="standalone"></a>\n'
                "---\n\n"
                "[a1](#x) [a2](#section-title) [a3](#y) [a4](#upper-title) "
                "[a5](#gt) [a6](#greater-title) [a7](#code-head) [a8](#pilot) "
                "[a9](#multi-setext) [a10](#multiline-title) "
                "[a11](#quoted-setext) [a12](#quoted-title) [a13](#standalone)\n"
            ),
        })
        self.assertEqual(errors, [])
        self.assertEqual(
            check_docs.anchors_from_text('<a class="anchor" id="x"></a>Section Title\n===\n'),
            {"x", "section-title"},
        )
        self.assertEqual(
            check_docs.anchors_from_text('<A ID="x"></A>Section Title\n---\n'),
            {"x", "section-title"},
        )
        self.assertEqual(
            check_docs.anchors_from_text('<a id="x"></a>\n---\n'),
            {"x"},
        )
        self.assertEqual(
            check_docs.anchors_from_text('<a id="x" />\n---\n'),
            {"x"},
        )
        self.assertEqual(
            check_docs.anchors_from_text('<a\n  id="Above-Rule"></a>\n---\n'),
            {"above-rule"},
        )

    def test_multiline_html_anchors_and_scoping_boundaries(self):
        errors = self.run_check({
            "README.md": (
                "<a\n"
                '  id="Multiline-ID"></a>\n\n'
                "<A\n"
                '  class="anchor"\n'
                '  NAME="Multiline-Upper"></A>\n\n'
                "> <a\n"
                '>   id="Quoted-Multiline"></a>\n\n'
                "- <a\n"
                '    id="List-Multiline"></a>\n\n'
                "<p><a\n"
                '  id="In-P-Tag"></a></p>\n\n'
                '## <a id="Heading-Anchor"></a>Section Heading\n\n'
                "<a\n"
                '  id="Above-Rule"></a>\n'
                "---\n\n"
                '<a href="https://example.com">Link Heading</a>\n'
                "===\n\n"
                "[m1](#Multiline-ID) [m2](#multiline-upper) "
                "[m3](#Quoted-Multiline) [m4](#List-Multiline) [m5](#In-P-Tag) "
                "[m6](#Heading-Anchor) [m7](#section-heading) "
                "[m8](#Above-Rule) [m9](#link-heading)\n"
            ),
        })
        self.assertEqual(errors, [])
        self.assertEqual(
            check_docs.anchors_from_text('<a\n  id="Above-Rule"></a>\n---\n'),
            {"above-rule"},
        )

    def test_html_anchors_in_code_comments_or_split_across_fences_are_ignored(self):
        errors = self.run_check({
            "README.md": (
                "```html\n"
                '<a id="Fenced-Backtick"></a>\n'
                "```\n\n"
                "~~~html\n"
                "<a\n"
                '  id="Fenced-Tilde"></a>\n'
                "~~~\n\n"
                '    <a id="Indented-Code"></a>\n\n'
                "<a\n"
                "```\n"
                "code\n"
                "```\n"
                'id="Split-Fence"></a>\n\n'
                "<a\n\n"
                'id="Split-Blank"></a>\n\n'
                '`<a id="Inline-Code"></a>`\n\n'
                "`<a\n"
                '  id="Multiline-Inline"></a>`\n\n'
                '<!-- <a id="Commented-Inline"></a> -->\n\n'
                "<!--\n"
                "<a\n"
                '  id="Commented-Multiline"></a>\n'
                "-->\n\n"
                r'\<a id="Escaped-Tag"></a>' "\n\n"
                '<aside id="Not-Anchor"></aside>\n'
                '<a broken <div id="Stolen-Id"></div>\n\n'
                "[b1](#Fenced-Backtick)\n"
                "[b2](#Fenced-Tilde)\n"
                "[b3](#Indented-Code)\n"
                "[b4](#Split-Fence)\n"
                "[b5](#Split-Blank)\n"
                "[b6](#Inline-Code)\n"
                "[b7](#Multiline-Inline)\n"
                "[b8](#Commented-Inline)\n"
                "[b9](#Commented-Multiline)\n"
                "[b10](#Escaped-Tag)\n"
                "[b11](#Not-Anchor)\n"
                "[b12](#Stolen-Id)\n"
            ),
        })
        self.assertEqual(errors, [
            "README.md:39: missing heading anchor: #Fenced-Backtick",
            "README.md:40: missing heading anchor: #Fenced-Tilde",
            "README.md:41: missing heading anchor: #Indented-Code",
            "README.md:42: missing heading anchor: #Split-Fence",
            "README.md:43: missing heading anchor: #Split-Blank",
            "README.md:44: missing heading anchor: #Inline-Code",
            "README.md:45: missing heading anchor: #Multiline-Inline",
            "README.md:46: missing heading anchor: #Commented-Inline",
            "README.md:47: missing heading anchor: #Commented-Multiline",
            "README.md:48: missing heading anchor: #Escaped-Tag",
            "README.md:49: missing heading anchor: #Not-Anchor",
            "README.md:50: missing heading anchor: #Stolen-Id",
        ])


if __name__ == "__main__":
    unittest.main()
