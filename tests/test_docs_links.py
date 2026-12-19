from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCE_DOCS = [
    "accessibility.md",
    "app-layout.md",
    "components.md",
    "content-rules.md",
    "coverage.md",
    "landing.md",
    "mobile-device-checklist.md",
    "mobile-routes.md",
    "mobile.md",
    "motion.md",
    "states.md",
    "tokens.md",
    "windows-app.md",
]


class DocsConsistencyTests(unittest.TestCase):
    def test_relative_markdown_and_html_links_resolve(self):
        files = [
            ROOT / "README.md",
            ROOT / "README.zh-CN.md",
            ROOT / "SKILL.md",
            ROOT / "CONTRIBUTING.md",
            ROOT / "NOTICE.md",
            ROOT / "CHANGELOG.md",
            ROOT / "assets" / "NOTICE.md",
            ROOT / "index.html",
        ] + sorted((ROOT / "references").glob("*.md"))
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
        windows = (ROOT / "references" / "windows-app.md").read_text(encoding="utf-8")
        for name in ("README.md", "README.zh-CN.md"):
            readme = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn('href="references/windows-app.md#6-33-recheck"', readme, name)
        self.assertIn('<a id="6-33-recheck"></a>', windows)
        self.assertIn("## 13. 6.33 关键差异复核", windows)
        self.assertIn("不是登录态逐屏截图", windows)

    def test_bilingual_readmes_share_structure_and_pinned_references(self):
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        self.assertIn("README.zh-CN.md", en)
        self.assertIn("README.md", zh)
        for text, label in ((en, "en"), (zh, "zh")):
            self.assertIn("<!-- TOKENS:core:start", text, label)
            self.assertIn("<!-- TOKENS:core:end", text, label)
            self.assertIn("https://saul-dsh.github.io/muse-ai-ui/", text, label)
            self.assertIn("@v0.1.0", text, label)
            self.assertIn("NOTICE.md", text, label)
            self.assertIn("CONTRIBUTING.md", text, label)
            self.assertIn("CHANGELOG.md", text, label)
            self.assertIn("dist/muse-ai-ui.min.css", text, label)
            self.assertIn("muse-btn", text, label)
        self.assertIn("Unofficial project", en)
        self.assertIn("非官方项目", zh)
        self.assertIn("Stability and versioning promise", en)
        self.assertIn("版本与稳定性承诺", zh)
        self.assertNotIn("@main/dist", en)
        self.assertNotIn("@main/dist", zh)

    def test_legal_and_contributing_docs_cover_boundaries(self):
        notice = (ROOT / "NOTICE.md").read_text(encoding="utf-8")
        assets_notice = (ROOT / "assets" / "NOTICE.md").read_text(encoding="utf-8")
        contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        for token in ("not affiliated", "font", "Lottie", "brand", "static", "MIT"):
            self.assertIn(token, notice)
        for token in ("No brand assets", "No personal data", "Unofficial", "preview"):
            self.assertIn(token, assets_notice)
        for token in ("Evidence and collection rules", "Redaction and privacy", "sync_tokens.py --check", "build_dist.py --check", "pull_request_template", "mobile-device-checklist"):
            self.assertIn(token, contributing)
        self.assertIn("## [0.1.0]", changelog)
        self.assertIn("v0.1.0", changelog)

    def test_github_templates_and_pages_workflow_exist(self):
        templates = ROOT / ".github" / "ISSUE_TEMPLATE"
        for name in ("config.yml", "new-version-diff.yml", "missed-rule.yml", "doc-error.yml", "new-component.yml"):
            path = templates / name
            self.assertTrue(path.exists(), f"missing issue template: {name}")
            self.assertGreater(path.stat().st_size, 100)
        template_text = "\n".join(p.read_text(encoding="utf-8") for p in sorted(templates.glob("*.yml")))
        for token in ("证据等级", "脱敏", "字体", "Lottie"):
            self.assertIn(token, template_text)
        pr = (ROOT / ".github" / "pull_request_template.md").read_text(encoding="utf-8")
        for token in ("Muse 版本", "证据等级", "sync_tokens.py --check", "build_dist.py --check", "check_content_rules.py", "unittest"):
            self.assertIn(token, pr)
        pages = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        for token in ("actions/configure-pages@v5", "actions/upload-pages-artifact@v3", "actions/deploy-pages@v4", "cp index.html", "cp -r assets"):
            self.assertIn(token, pages)
        ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("scripts/build_dist.py --check", ci)
        self.assertIn("assets/ index.html", ci)

    def test_pages_gallery_uses_only_local_assets_and_short_labels(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        for token in (
            'href="assets/demo.html"',
            'href="assets/demo-mobile.html"',
            'href="assets/demo-mobile-routes.html"',
            'src="assets/preview/desktop-light.png"',
            "assets/muse-tokens.css",
            "assets/muse-kit.css",
            "Unofficial",
            "prefers-reduced-motion",
        ):
            self.assertIn(token, html)
        self.assertNotIn("<script", html)
        self.assertNotIn("fonts.googleapis.com", html)
        local_srcs = re.findall(r'src="(assets/[^"]+)"', html)
        self.assertGreaterEqual(len(local_srcs), 4)
        for src in local_srcs:
            self.assertTrue((ROOT / src).exists(), src)

    def test_accessibility_doc_covers_focus_live_regions_and_contrast(self):
        text = (ROOT / "references" / "accessibility.md").read_text(encoding="utf-8")
        for token in (
            "aria-modal",
            "inert",
            "Esc",
            "归还",
            "aria-live",
            "aria-busy",
            "role=\"alert\"",
            "WCAG 2.2 AA",
            "深色主按钮",
            "prefers-reduced-motion",
            "44×44px",
            "states.md",
            "mobile-device-checklist.md",
            "forced-colors",
        ):
            self.assertIn(token, text)
        self.assertIn(".muse-sr-only", (ROOT / "assets" / "muse-kit.css").read_text(encoding="utf-8"))

    def test_states_matrix_has_required_columns_and_component_rows(self):
        text = (ROOT / "references" / "states.md").read_text(encoding="utf-8")
        header = next(line for line in text.splitlines() if line.startswith("| 组件组"))
        for column in (
            "默认",
            "Hover",
            "Active",
            "Focus",
            "Disabled",
            "Loading",
            "Error",
            "Empty",
            "长文案 / 混排",
            "RTL",
            "减弱动效",
        ):
            self.assertIn(column, header)
        for group in (
            "胶囊按钮",
            "图标圆钮",
            "输入框 / 聊天输入胶囊",
            "聊天气泡",
            "分段控件",
            "列表行 / 任务行",
            "Dock 项",
            "底部弹层 / 对话框",
            "菜单 / 下拉项",
            "设置行 / 开关",
            "资源库卡片",
        ):
            self.assertIn(group, text)
        self.assertNotIn("none 状态只靠颜色", text)

    def test_mobile_device_checklist_is_explicitly_untested_and_split_by_platform(self):
        text = (ROOT / "references" / "mobile-device-checklist.md").read_text(encoding="utf-8")
        for token in (
            "iOS Safari 真机",
            "Android Chrome 真机",
            "未测",
            "待填",
            "16px",
            "visualViewport",
            "interactive-widget",
            "env(safe-area-inset-bottom)",
            "回填",
        ):
            self.assertIn(token, text)


if __name__ == "__main__":
    unittest.main()