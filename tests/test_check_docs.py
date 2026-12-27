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

    def test_only_links_that_github_renders_are_checked(self):
        for name, text, expected in (
            ("closing fence indented too far",
             "```\n    ```\n[a](no.md)\n   ```\n[b](yes.md)\n", [(5, "yes.md")]),
            ("closing fence indented in a list item",
             "- x\n\n  ```\n      ```\n  [a](no.md)\n     ```\n  [b](yes.md)\n", [(7, "yes.md")]),
            ("fence that ends with its quote", "> ```\n> [a](no.md)\n\n[b](yes.md)\n", [(4, "yes.md")]),
            ("code spans in table cells",
             "| a | b |\n| - | - |\n| ` | [a](yes.md) ` |\n| `x \\| [b](no.md)` | y |\n", [(3, "yes.md")]),
            ("item 2 cannot interrupt a paragraph", "a `x\n2. [b](no.md)`\n", []),
            ("item 2 below a quote starts a list", "> a `x\n2. [b](yes.md)`\n", [(2, "yes.md")]),
            ("HTML in a block and in a paragraph",
             'x\n\n<p>\n<img src="yes.svg">\n</p>\n\ny\n<a href="yes.md">z</a>\n',
             [(4, "yes.svg"), (8, "yes.md")]),
            ("wrapped links", "[a\nb](yes.md) [c](\nyes.md)\n", [(2, "yes.md"), (3, "yes.md")]),
            ("reference definition, not a footnote",
             "[a][b] [^1]\n\n[b]: yes.md 'title'\n\n[^1]: no\n", [(3, "yes.md")]),
            ("backslashes in a title in parentheses",
             "[a](yes.md (C:\\temp)) [b](yes.md (c\\(d\\)))\n", [(1, "yes.md"), (1, "yes.md")]),
            ("link that is never closed",
             "[a](docs/guide-to-the-first-steps.md and [b](yes.md)\n", [(1, "yes.md")]),
            ("parentheses in parentheses, up to 32 deep",
             f"[a](yes{'(1' * 32}{')' * 32}.md) [b](no{'(1' * 33}{')' * 33}.md)\n",
             [(1, f"yes{'(1' * 32}{')' * 32}.md")]),
        ):
            with self.subTest(name):
                self.assertEqual(list(check_docs.link_targets(text)), expected)

    def test_only_anchors_that_github_renders_are_found(self):
        for name, text, found, missing in (
            ("upper case", '<a id="CES-2027"></a> <A class="x" NAME=Second></A>\n',
             ["CES-2027", "ces-2027", "second"], []),
            ("tag over two lines", '<a\n  id="split"></a>\n', ["split"], []),
            ("closing > read as a quote", '<a\n  id="split"\n></a>\n', [], ["split"]),
            ("other attributes and tags, code and comments",
             '<a data-id="a" href="?id=\'b\'"></a> <b id="c"></b> \\<a id="d"></a> `<a id="e"></a>`\n\n'
             '    <a id="f"></a>\n\n```\n<a id="g"></a>\n## H\n```\n<!-- <a id="i"></a> -->\n',
             [], ["a", "b", "c", "d", "e", "f", "g", "h", "i"]),
            ("anchor in a heading", '## <a id="X"></a>One\n\n<a id="Y"></a>Two\n---\n',
             ["x", "one", "y", "two"], []),
            ("markup in a heading",
             "## [A](g.md) `x_1` _y_ &amp; ![no](g.md)z\n", ["a-x_1-y--z"], []),
        ):
            with self.subTest(name):
                links = "".join(f"[x](g.md#{anchor})\n" for anchor in found + missing)
                errors = self.run_check({"README.md": links, "g.md": text})
                self.assertEqual([error.rpartition("#")[2] for error in errors], missing)


if __name__ == "__main__":
    unittest.main()
