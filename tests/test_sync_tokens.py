from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "sync_tokens.py"
FILES = [
    "tokens/tokens.json",
    "README.md",
    "README.zh-CN.md",
    "references/tokens.md",
    "assets/muse-tokens.css",
]


def load_module():
    spec = importlib.util.spec_from_file_location("sync_tokens", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class SyncTokensTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_module()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def copy_repo_files(self) -> Path:
        for rel in FILES:
            src = ROOT / rel
            dst = self.dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        return self.dir

    def run_cli(self, *args: str):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.mod.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_repository_tokens_are_in_sync(self):
        code, stdout, stderr = self.run_cli("--check")
        self.assertEqual(code, 0, stdout + stderr)
        self.assertIn("in sync", stdout)

    def test_check_detects_css_drift_then_regenerates(self):
        root = self.copy_repo_files()
        css = root / "assets/muse-tokens.css"
        original = css.read_text(encoding="utf-8")
        css.write_text(original + "\n/* manual edit */\n", encoding="utf-8")
        code, stdout, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 1, stdout + stderr)
        self.assertIn("assets/muse-tokens.css", stderr)
        code, _, _ = self.run_cli("--root", str(root))
        self.assertEqual(code, 0)
        self.assertEqual(css.read_text(encoding="utf-8"), original)

    def test_check_detects_readme_table_drift(self):
        root = self.copy_repo_files()
        readme = root / "README.md"
        original = readme.read_text(encoding="utf-8")
        readme.write_text(original.replace("`#cbe5ff`", "`#ffffff`", 1), encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 1, stderr)
        self.assertIn("README.md", stderr)
        self.assertEqual(self.run_cli("--root", str(root))[0], 0)
        self.assertEqual(readme.read_text(encoding="utf-8"), original)

    def test_check_detects_zh_readme_table_drift(self):
        root = self.copy_repo_files()
        readme = root / "README.zh-CN.md"
        original = readme.read_text(encoding="utf-8")
        readme.write_text(original.replace("`#cbe5ff`", "`#ffffff`", 1), encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 1, stderr)
        self.assertIn("README.zh-CN.md", stderr)
        self.assertEqual(self.run_cli("--root", str(root))[0], 0)
        self.assertEqual(readme.read_text(encoding="utf-8"), original)

    def test_english_and_chinese_tables_use_their_own_labels(self):
        data = self.mod.load_tokens(ROOT / "tokens/tokens.json")
        en = self.mod.render_core_table(data, "en")
        zh = self.mod.render_core_table(data, "zh")
        self.assertIn("| Token | Light | Dark |", en)
        self.assertIn("Page background · `--bg-primary`", en)
        self.assertIn("| 令牌 | 浅色 | 深色 |", zh)
        self.assertIn("页面底色 · `--bg-primary`", zh)

    def test_missing_english_label_returns_exit_2(self):
        root = self.copy_repo_files()
        path = root / "tokens/tokens.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        del data["doc_tables"]["core_readme"][0]["label_en"]
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 2)
        self.assertIn("English label", stderr)

    def test_check_detects_tokens_doc_drift(self):
        root = self.copy_repo_files()
        doc = root / "references/tokens.md"
        original = doc.read_text(encoding="utf-8")
        doc.write_text(original.replace("`--fill-warning` | `#eab30826`", "`--fill-warning` | `#000000`", 1), encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 1, stderr)
        self.assertIn("references/tokens.md", stderr)
        self.assertEqual(self.run_cli("--root", str(root))[0], 0)
        self.assertEqual(doc.read_text(encoding="utf-8"), original)

    def test_generation_is_idempotent(self):
        root = self.copy_repo_files()
        code, stdout, _ = self.run_cli("--root", str(root))
        self.assertEqual(code, 0)
        self.assertIn("already in sync", stdout)

    def test_resolution_chain_and_dark_overrides(self):
        data = self.mod.load_tokens(ROOT / "tokens/tokens.json")
        light, dark = self.mod.resolve_tokens(data)
        self.assertEqual(light["--hatch-primary-action-background"], "#0064d4")
        self.assertEqual(dark["--hatch-primary-action-background"], "#1793ff")
        self.assertEqual(light["--fill-warning"], "#eab30826")
        self.assertEqual(dark["--fill-warning"], "#fbbf2426")
        self.assertEqual(light["--chat-user-bubble"], "#cbe5ff")
        self.assertEqual(dark["--chat-user-bubble"], "#0074e8")
        self.assertEqual(light["--text-secondary"], "#00040996")
        self.assertEqual(dark["--text-secondary"], "#f2f7ff87")

    def test_unknown_doc_token_returns_exit_2(self):
        root = self.copy_repo_files()
        path = root / "tokens/tokens.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["doc_tables"]["core_readme"][0]["token"] = "--not-a-token"
        path.write_text(json.dumps(data), encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 2)
        self.assertIn("unknown token", stderr)

    def test_dark_token_missing_in_root_returns_exit_2(self):
        root = self.copy_repo_files()
        path = root / "tokens/tokens.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["dark"][0]["vars"]["--orphan-token"] = "#000"
        path.write_text(json.dumps(data), encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 2)
        self.assertIn("not defined in root", stderr)

    def test_missing_marker_returns_exit_2(self):
        root = self.copy_repo_files()
        readme = root / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8").replace("TOKENS:core:start", "TOKENS:renamed:start"), encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 2)
        self.assertIn("TOKENS:core", stderr)

    def test_circular_reference_is_rejected(self):
        with self.assertRaises(self.mod.TokenError):
            self.mod._resolve_value(
                "--a",
                "light",
                {"--a": "var(--b)", "--b": "var(--a)"},
                {},
            )


if __name__ == "__main__":
    unittest.main()