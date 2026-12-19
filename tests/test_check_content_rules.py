from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_content_rules.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"


def load_module():
    spec = importlib.util.spec_from_file_location("check_content_rules", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class CheckContentRulesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_module()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name: str, content: str) -> Path:
        path = self.dir / name
        path.write_text(content, encoding="utf-8")
        return path

    def run_cli(self, *args: str):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.mod.main(list(args))
        stdout = out.getvalue()
        data = None
        if "--json" in args:
            data = json.loads(stdout)
        return code, stdout, err.getvalue(), data

    def codes(self, data: dict) -> list[str]:
        return [r["code"] for r in data["results"] if not r["exempted"]]

    def assert_no_rules(self, html: str):
        path = self.write("page.html", html)
        code, stdout, stderr, data = self.run_cli(str(path), "--json")
        self.assertEqual(data["errors"], 0, stdout)
        self.assertEqual(data["warnings"], 0, stdout)
        self.assertEqual(code, 0, stdout + stderr)

    # ---------- exit codes and JSON contract ----------

    def test_exit_code_matrix_and_json_schema(self):
        valid = self.write("valid.html", (FIXTURES / "valid.html").read_text(encoding="utf-8"))
        code, _, _, data = self.run_cli(str(valid), "--json")
        self.assertEqual(code, 0)
        self.assertTrue(data["ok"])
        self.assertEqual(data["schema_version"], "2.0")
        self.assertEqual(data["tool"]["name"], "check_content_rules")
        self.assertIn("supported_python", data["tool"])
        self.assertEqual(data["invalid_inputs"], [])
        for key in ("files", "errors", "warnings", "exempted", "results"):
            self.assertIn(key, data)

        bad = self.write("bad.html", (FIXTURES / "violations.html").read_text(encoding="utf-8"))
        code, _, _, data = self.run_cli(str(bad), "--json")
        self.assertEqual(code, 1)
        self.assertGreater(data["errors"], 0)

        # A valid directory plus a nonexistent path is an invalid invocation (exit 2)
        # even though the valid files are still checked and reported.
        code, _, _, data = self.run_cli(str(self.dir), str(self.dir / "missing.html"), "--json")
        self.assertEqual(code, 2)
        self.assertFalse(data["ok"])
        self.assertIn("missing.html", data["invalid_inputs"][0]["path"])
        self.assertEqual(data["invalid_inputs"][0]["reason"], "not_found")
        self.assertTrue(data["files"])

        code, _, _, data = self.run_cli(str(self.dir / "nope"), "--json")
        self.assertEqual(code, 2)
        self.assertEqual(data["invalid_inputs"][0]["reason"], "not_found")

        txt = self.write("notes.txt", "not html")
        code, _, _, data = self.run_cli(str(txt), "--json")
        self.assertEqual(code, 2)
        self.assertEqual(data["invalid_inputs"][0]["reason"], "unsupported_extension")

        empty = self.dir / "empty"
        empty.mkdir()
        code, _, _, data = self.run_cli(str(empty), "--json")
        self.assertEqual(code, 2)
        self.assertEqual(data["invalid_inputs"][0]["reason"], "no_supported_files_found")

    def test_bundled_assets_pass(self):
        code, stdout, stderr, data = self.run_cli(str(ROOT / "assets"), "--json")
        self.assertEqual(code, 0, stdout + stderr)
        self.assertEqual(data["errors"], 0)
        self.assertGreaterEqual(len(data["files"]), 6)

    # ---------- accessible names ----------

    def test_icon_name_is_not_skipped_for_component_whitelist(self):
        path = self.write(
            "chip.html",
            '<button class="muse-chip"><svg viewBox="0 0 24 24"></svg></button>',
        )
        code, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(code, 1)
        self.assertIn("ICON_NAME", self.codes(data))

    def test_skip_copy_classes_still_allow_named_row_actions(self):
        self.assert_no_rules(
            '<button class="muse-row"><span class="muse-row__label">'
            "这是一个很长很长很长很长的会话标题"
            "</span></button>"
        )

    def test_icon_button_requires_aria_label_not_title(self):
        self.assert_no_rules(
            '<button aria-label="关闭"><svg viewBox="0 0 24 24"></svg></button>'
        )
        path = self.write(
            "title-only.html",
            '<button title="关闭"><svg viewBox="0 0 24 24"></svg></button>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertIn("ICON_NAME", self.codes(data))

    def test_aria_labelledby_resolution_and_dangling_reference(self):
        self.assert_no_rules(
            '<span id="close-label">关闭面板</span>'
            '<button aria-labelledby="close-label"><svg></svg></button>'
        )
        path = self.write(
            "dangling.html",
            '<button aria-labelledby="missing-label"><svg></svg></button>',
        )
        code, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(code, 1)
        self.assertIn("ARIA_LABELLEDBY_DANGLING", self.codes(data))

        path = self.write(
            "empty-label.html",
            '<span id="empty"></span><button aria-labelledby="empty"><svg></svg></button>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertIn("ARIA_LABELLEDBY_DANGLING", self.codes(data))

    def test_sr_only_text_names_button_but_is_not_counted_as_visible_label(self):
        self.assert_no_rules(
            '<button class="muse-btn">'
            '<span class="sr-only">这是一段非常非常长用于屏幕阅读器的隐藏说明文字</span>'
            "保存</button>"
        )

    def test_hidden_text_is_not_accessible_name_or_label_length(self):
        path = self.write(
            "hidden-only.html",
            '<button class="muse-btn"><span hidden>这是一段很长的隐藏说明文字</span></button>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["ICON_NAME"], self.codes(data))

        self.assert_no_rules(
            '<button class="muse-btn">'
            '<span style="display:none">这是一段非常非常长的隐藏说明文字</span>'
            "保存</button>"
        )

    # ---------- button copy, wrap, truncation ----------

    def test_button_copy_limits_punctuation_and_br(self):
        path = self.write("cn7.html", '<button class="muse-btn">这是七个字的按钮</button>')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["BUTTON_LABEL_WARN"], self.codes(data))

        path = self.write("cn9.html", '<button class="muse-btn">这是九个字的按钮了呀</button>')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["BUTTON_LABEL_LONG"], self.codes(data))

        path = self.write("en4.html", '<button class="muse-btn">Save all changes now</button>')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["BUTTON_LABEL_WARN"], self.codes(data))

        path = self.write("en5.html", '<button class="muse-btn">Save all changes right now</button>')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["BUTTON_LABEL_LONG"], self.codes(data))

        path = self.write("mixed.html", '<button class="muse-btn">保存 PDF 文件</button>')
        self.assert_no_rules(path.read_text(encoding="utf-8"))

        path = self.write("punct.html", '<button class="muse-btn">保存更改。</button>')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["BUTTON_PUNCT"], self.codes(data))

        path = self.write("br.html", '<button class="muse-btn">保存<br>并继续</button>')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["BUTTON_BR"], self.codes(data))

    def test_inline_white_space_requires_wrap_class(self):
        path = self.write(
            "normal.html",
            '<button class="muse-btn" style="white-space: normal">保存更改</button>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["BUTTON_WHITE_SPACE"], self.codes(data))
        self.assert_no_rules(
            '<button class="muse-btn muse-btn--wrap" style="white-space: normal">保存更改</button>'
        )

    def test_primary_cta_truncation_includes_descendants_and_excludes_size_modifiers(self):
        path = self.write(
            "own-truncate.html",
            '<button class="muse-btn muse-btn--primary truncate">保存更改</button>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertIn("PRIMARY_CTA_TRUNCATE", self.codes(data))

        for cls in ("muse-clamp-2", "muse-clamp-4", "line-clamp-4"):
            path = self.write(
                "child-truncate.html",
                f'<button class="muse-btn muse-btn--primary"><span class="{cls}">保存更改</span></button>',
            )
            _, _, _, data = self.run_cli(str(path), "--json")
            self.assertIn("PRIMARY_CTA_TRUNCATE", self.codes(data), cls)

        self.assert_no_rules(
            '<button class="muse-btn muse-btn--lg muse-btn--block muse-truncate">查看全部</button>'
        )

    # ---------- other interactive elements and images ----------

    def test_input_role_button_and_img_alt(self):
        self.assert_no_rules('<input type="submit" value="保存更改">')

        path = self.write("input-empty.html", '<input type="button" value="">')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertIn("ICON_NAME", self.codes(data))

        path = self.write("input-long.html", '<input type="button" value="这是很长的提交按钮文本">')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertIn("BUTTON_LABEL_LONG", self.codes(data))

        path = self.write("role-icon.html", '<div role="button"><svg></svg></div>')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertIn("ICON_NAME", self.codes(data))

        self.assert_no_rules('<div role="button" aria-label="关闭">×</div>')

        path = self.write(
            "role-br.html",
            '<div role="button" aria-label="关闭">关闭<br>面板</div>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertIn("BUTTON_BR", self.codes(data))

        path = self.write("img-no-alt.html", '<img src="x.png">')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["IMG_ALT_MISSING"], self.codes(data))
        self.assert_no_rules('<img src="x.png" alt="">')

        path = self.write("input-image.html", '<input type="image" src="x.png">')
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["IMG_ALT_MISSING"], self.codes(data))

    # ---------- CSS cascade ----------

    def test_css_cascade_and_overrides(self):
        valid = FIXTURES / "valid.css"
        overridden = FIXTURES / "overridden.css"

        code, _, _, data = self.run_cli(str(valid), "--json")
        self.assertEqual(code, 0, data)
        code, _, _, data = self.run_cli(str(overridden), "--json")
        self.assertEqual(code, 1)
        self.assertEqual(["CSS_NOWRAP"], self.codes(data))

        path = self.write(
            "override-later.css",
            ".muse-btn { white-space: nowrap; }\n.muse-btn { white-space: normal; }\n",
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["CSS_NOWRAP"], self.codes(data))

        path = self.write(
            "restored.css",
            ".muse-btn { white-space: normal; }\n.muse-btn { white-space: nowrap; }\n",
        )
        code, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(code, 0, data)

        path = self.write(
            "important.css",
            ".muse-btn { white-space: normal !important; }\n.muse-btn { white-space: nowrap; }\n",
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["CSS_NOWRAP"], self.codes(data))

        path = self.write(
            "wrap-only.css",
            ".muse-btn--wrap { white-space: normal; }\n",
        )
        code, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(code, 0, data)

        path = self.write("empty-base.css", ".muse-btn { color: red; }\n")
        _, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(["CSS_NOWRAP"], self.codes(data))

        path = self.write(
            "grouped.css",
            "/* } tricky comment */\n.muse-btn, .other { white-space: nowrap; }\n",
        )
        code, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(code, 0, data)

    # ---------- exemptions ----------

    def test_inline_exemptions_are_reported_and_need_reason(self):
        code, _, _, data = self.run_cli(str(FIXTURES / "exempt.html"), "--json")
        self.assertEqual(code, 0)
        self.assertEqual(data["errors"], 0)
        self.assertEqual(data["exempted"], 1)
        exempted = [r for r in data["results"] if r["exempted"]]
        self.assertEqual(exempted[0]["code"], "BUTTON_LABEL_LONG")
        self.assertEqual(exempted[0]["exemption_reason"], "品牌固定文案")

        path = self.write(
            "exempt-no-reason.html",
            '<button class="muse-btn">这是固定品牌的长按钮 <!-- muse-check-ignore: BUTTON_LABEL_LONG --></button>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        codes = self.codes(data)
        self.assertIn("EXEMPTION_REASON_MISSING", codes)
        self.assertIn("BUTTON_LABEL_LONG", codes)
        self.assertEqual(data["exempted"], 0)

        path = self.write(
            "exempt-one-code.html",
            '<button class="muse-btn">这是固定品牌的长按钮<br>继续 '
            '<!-- muse-check-ignore: BUTTON_LABEL_LONG | 品牌固定文案 --></button>',
        )
        _, _, _, data = self.run_cli(str(path), "--json")
        codes = self.codes(data)
        self.assertIn("BUTTON_BR", codes)
        self.assertNotIn("BUTTON_LABEL_LONG", codes)

        path = self.write(
            "exempt.css",
            ".muse-btn { white-space: normal; } /* muse-check-ignore: CSS_NOWRAP | 反例演示 */\n",
        )
        code, _, _, data = self.run_cli(str(path), "--json")
        self.assertEqual(code, 0, data)
        self.assertEqual(data["exempted"], 1)


if __name__ == "__main__":
    unittest.main()