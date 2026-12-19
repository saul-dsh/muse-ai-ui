from __future__ import annotations

import contextlib
import importlib.util
import io
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "build_dist.py"
FILES = [
    "assets/muse-tokens.css",
    "assets/muse-kit.css",
    "assets/muse-windows.css",
    "dist/muse-ai-ui.css",
    "dist/muse-ai-ui.min.css",
]


def load_module():
    spec = importlib.util.spec_from_file_location("build_dist", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class BuildDistTests(unittest.TestCase):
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

    def test_repository_dist_is_in_sync(self):
        code, stdout, stderr = self.run_cli("--check")
        self.assertEqual(code, 0, stdout + stderr)
        self.assertIn("in sync", stdout)

    def test_combined_bundle_contains_all_sources(self):
        combined = (ROOT / "dist/muse-ai-ui.css").read_text(encoding="utf-8")
        self.assertIn("--hatch-primary-action-background", combined)
        self.assertIn(".muse-btn", combined)
        self.assertIn(".muse-dock--windows", combined)
        self.assertIn("unofficial Muse-style UI kit", combined)
        self.assertTrue(combined.startswith("/*!"))

    def test_minified_bundle_is_smaller_and_keeps_media_blocks(self):
        combined = (ROOT / "dist/muse-ai-ui.css").read_text(encoding="utf-8")
        minified = (ROOT / "dist/muse-ai-ui.min.css").read_text(encoding="utf-8")
        self.assertLess(len(minified), len(combined))
        self.assertIn("@media (prefers-reduced-motion:reduce)", minified)
        self.assertIn(".muse-sr-only", minified)
        self.assertNotIn("/* ===== ", minified)
        self.assertEqual(minified.count("/*"), 1)
        self.assertEqual(minified.count("{"), minified.count("}"))

    def test_check_detects_drift_then_regenerates(self):
        root = self.copy_repo_files()
        dist = root / "dist/muse-ai-ui.min.css"
        original = dist.read_text(encoding="utf-8")
        dist.write_text(original + ".muse-bad{}", encoding="utf-8")
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 1, stderr)
        self.assertIn("dist/muse-ai-ui.min.css", stderr)
        self.assertEqual(self.run_cli("--root", str(root))[0], 0)
        self.assertEqual(dist.read_text(encoding="utf-8"), original)

    def test_missing_input_returns_exit_2(self):
        root = self.copy_repo_files()
        (root / "assets/muse-windows.css").unlink()
        code, _, stderr = self.run_cli("--root", str(root), "--check")
        self.assertEqual(code, 2)
        self.assertIn("assets/muse-windows.css", stderr)

    def test_generation_is_idempotent(self):
        root = self.copy_repo_files()
        code, stdout, _ = self.run_cli("--root", str(root))
        self.assertEqual(code, 0)
        self.assertIn("already in sync", stdout)

    def test_minifier_preserves_strings(self):
        css = '/* note */ .x { content: "a ; b { c }"; margin: 0 calc(1px + 2px); }'
        mini = self.mod.minify_css(css)
        self.assertIn('content:"a ; b { c }"', mini)
        self.assertIn("calc(1px + 2px)", mini)
        self.assertNotIn("note", mini)


if __name__ == "__main__":
    unittest.main()