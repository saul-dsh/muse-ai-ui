from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCE_DOCS = [
    "app-layout.md",
    "components.md",
    "content-rules.md",
    "landing.md",
    "mobile.md",
    "mobile-routes.md",
    "motion.md",
    "tokens.md",
    "windows-app.md",
]


class DocsConsistencyTests(unittest.TestCase):
    def test_relative_markdown_and_html_links_resolve(self):
        files = [ROOT / "README.md", ROOT / "SKILL.md"] + sorted((ROOT / "references").glob("*.md"))
        link_re = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")
        attr_re = re.compile(r'(?:href|src)="([^"]+)"')
        missing = []
        for path in files:
            text = path.read_text(encoding="utf-8")
            links = link_re.findall(text) + attr_re.findall(text)
            for link in links:
                if link.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = link.split("#", 1)[0]
                if not target:
                    continue
                if not (path.parent / target).exists():
                    missing.append(f"{path.relative_to(ROOT)} -> {link}")
        self.assertEqual(missing, [], "\n".join(missing))

    def test_every_reference_doc_declares_evidence_grade(self):
        for name in REFERENCE_DOCS:
            text = (ROOT / "references" / name).read_text(encoding="utf-8")
            head = "\n".join(text.splitlines()[:12])
            self.assertIn("**证据等级**", head, f"{name} is missing an evidence grade banner")
            self.assertIn("evidence.md", head, f"{name} does not link evidence.md")

    def test_evidence_doc_defines_all_grades_and_matrix(self):
        text = (ROOT / "references" / "evidence.md").read_text(encoding="utf-8")
        for grade in ("**A**", "**B**", "**C**", "**D**", "**P**"):
            self.assertIn(grade, text)
        self.assertIn("采集与复核版本矩阵", text)
        self.assertIn("方法论边界", text)
        self.assertIn("50+", text)
        self.assertIn("`.dark`", text)

    def test_coverage_matrix_has_required_columns_and_legend(self):
        text = (ROOT / "references" / "coverage.md").read_text(encoding="utf-8")
        header = next(line for line in text.splitlines() if line.startswith("| 界面 / 弹层组"))
        for column in ("平台", "默认（浅色）", "深色", "展开 / 弹层", "键盘焦点", "减弱动效", "采集 / 复核", "证据链接与说明", "等级"):
            self.assertIn(column, header)
        self.assertIn("**✅**", text)
        self.assertIn("**◐**", text)
        self.assertIn("**○**", text)
        self.assertIn("**—**", text)
        self.assertIn("未覆盖与已知缺口", text)

    def test_readme_badge_points_to_windows_633_recheck_anchor(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        windows = (ROOT / "references" / "windows-app.md").read_text(encoding="utf-8")
        self.assertIn('href="references/windows-app.md#6-33-recheck"', readme)
        self.assertIn('<a id="6-33-recheck"></a>', windows)
        self.assertIn("## 13. 6.33 关键差异复核", windows)
        self.assertIn("不是登录态逐屏截图", windows)


if __name__ == "__main__":
    unittest.main()