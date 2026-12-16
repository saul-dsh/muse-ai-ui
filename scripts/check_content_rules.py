#!/usr/bin/env python3
"""Deterministic checks for muse-ai-ui content rules.

Usage:
    python scripts/check_content_rules.py assets/ path/to/page.html

Exit code 0 when no errors, 1 when errors are found.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SKIP_BUTTON_CLASSES = {
    # Whole-row / whole-card actions: their children are titles/descriptions,
    # not a compact action label.
    "muse-idea__btn",
    "muse-goal__label",
    "muse-chip",
    "muse-sheet-row",
    "muse-listcell",
    "muse-row",
    "muse-task",
    "muse-goal-cat",
    "muse-route__title-btn",
}

IGNORED_DIRS = {".git", "node_modules", "dist", "build", ".next", ".venv"}
CN_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
EN_WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\-][A-Za-zÀ-ÖØ-öø-ÿ]+)*")


class Rule:
    def __init__(self, level: str, code: str, path: Path, line: int, message: str):
        self.level = level
        self.code = code
        self.path = path
        self.line = line
        self.message = message

    def as_dict(self) -> dict:
        return {
            "level": self.level,
            "code": self.code,
            "path": str(self.path),
            "line": self.line,
            "message": self.message,
        }

    def __str__(self) -> str:
        return f"{self.path}:{self.line}: {self.level}: [{self.code}] {self.message}"


class ButtonParser(HTMLParser):
    def __init__(self, path: Path, args: argparse.Namespace, rules: list[Rule]):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.args = args
        self.rules = rules
        self.buttons: list[dict] = []
        self.ignore_depth = 0

    def _add(self, level: str, code: str, line: int, message: str) -> None:
        self.rules.append(Rule(level, code, self.path, line, message))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if tag in {"br"}:
            if self.buttons:
                self.buttons[-1]["has_br"] = True
            return

        if tag in {"svg", "script", "style"}:
            self.ignore_depth += 1
            return

        if tag == "button":
            self.buttons.append(
                {
                    "line": self.getpos()[0],
                    "attrs": attr_map,
                    "classes": set(attr_map.get("class", "").split()),
                    "text_parts": [],
                    "has_br": False,
                }
            )

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "br" and self.buttons:
            self.buttons[-1]["has_br"] = True

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in {"svg", "script", "style"}:
            self.ignore_depth = max(0, self.ignore_depth - 1)
            return
        if tag == "button" and self.buttons:
            self._finish_button(self.buttons.pop())

    def handle_data(self, data: str) -> None:
        if self.buttons and self.ignore_depth == 0:
            self.buttons[-1]["text_parts"].append(data)

    def _finish_button(self, btn: dict) -> None:
        attrs = btn["attrs"]
        classes = btn["classes"]
        line = btn["line"]

        if classes & SKIP_BUTTON_CLASSES:
            return

        text = " ".join("".join(btn["text_parts"]).split())
        aria_name = (
            attrs.get("aria-label", "").strip()
            or attrs.get("aria-labelledby", "").strip()
            or attrs.get("title", "").strip()
        )

        if btn["has_br"]:
            self._add("error", "BUTTON_BR", line, "按钮标签内禁止 <br> 手动换行")

        if not text and not aria_name:
            self._add("error", "ICON_NAME", line, "仅图标按钮缺少 aria-label/aria-labelledby/title")
            return

        if text:
            cn_count = len(CN_RE.findall(text))
            en_words = len(EN_WORD_RE.findall(text))

            if cn_count > self.args.max_cn:
                self._add(
                    "error",
                    "BUTTON_LABEL_LONG",
                    line,
                    f"按钮中文文案 {cn_count} 字，超过硬上限 {self.args.max_cn} 字：{text!r}",
                )
            elif cn_count > self.args.warn_cn:
                self._add(
                    "warning",
                    "BUTTON_LABEL_WARN",
                    line,
                    f"按钮中文文案 {cn_count} 字，建议不超过 {self.args.warn_cn} 字：{text!r}",
                )

            if en_words > self.args.max_words:
                self._add(
                    "error",
                    "BUTTON_LABEL_LONG",
                    line,
                    f"按钮英文文案 {en_words} 词，超过硬上限 {self.args.max_words} 词：{text!r}",
                )
            elif en_words > self.args.warn_words:
                self._add(
                    "warning",
                    "BUTTON_LABEL_WARN",
                    line,
                    f"按钮英文文案 {en_words} 词，建议不超过 {self.args.warn_words} 词：{text!r}",
                )

            terminal = re.search(r"[。！？!?]$", text)
            if not terminal and text.endswith(".") and not text.endswith("..."):
                terminal = re.search(r"\.$", text)
            if terminal:
                self._add("warning", "BUTTON_PUNCT", line, f"按钮标签不加句末标点：{text!r}")

        style = attrs.get("style", "")
        has_wrap = "muse-btn--wrap" in classes
        if re.search(r"white-space\s*:\s*normal", style, re.I) and not has_wrap:
            self._add(
                "error",
                "BUTTON_WHITE_SPACE",
                line,
                "按钮声明了 white-space: normal，但没有使用 .muse-btn--wrap 显式例外",
            )

        is_primary_cta = bool(
            classes & {"muse-btn--primary", "muse-btn--lg", "muse-btn--block", "muse-invite__cta"}
        )
        trunc_classes = classes & {"truncate", "text-ellipsis", "line-clamp-1", "line-clamp-2", "muse-truncate"}
        if trunc_classes and is_primary_cta:
            self._add(
                "error",
                "PRIMARY_CTA_TRUNCATE",
                line,
                f"主 CTA 不允许省略/截断类：{', '.join(sorted(trunc_classes))}",
            )


def check_html(path: Path, args: argparse.Namespace) -> list[Rule]:
    rules: list[Rule] = []
    parser = ButtonParser(path, args, rules)
    try:
        parser.feed(path.read_text(encoding="utf-8", errors="replace"))
        parser.close()
    except Exception as exc:  # pragma: no cover - defensive
        rules.append(Rule("error", "PARSE_ERROR", path, 0, f"无法解析 HTML：{exc}"))
    return rules


def check_css(path: Path) -> list[Rule]:
    rules: list[Rule] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    blocks = list(re.finditer(r"\.muse-btn\s*\{([^}]*)\}", text, re.S))
    if blocks and not any(re.search(r"white-space\s*:\s*nowrap", b.group(1), re.I) for b in blocks):
        line = text[: blocks[0].start()].count("\n") + 1
        rules.append(
            Rule("error", "CSS_NOWRAP", path, line, "CSS 中 .muse-btn 缺少 white-space: nowrap")
        )
    return rules


def is_ignored(path: Path) -> bool:
    return any(part in IGNORED_DIRS for part in path.parts)


def collect_files(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in targets:
        p = Path(raw)
        if p.is_dir():
            for ext in ("*.html", "*.htm", "*.css"):
                files.extend(f for f in p.rglob(ext) if f.is_file() and not is_ignored(f))
        elif p.is_file() and p.suffix.lower() in {".html", ".htm", ".css"}:
            files.append(p)
        else:
            print(f"skip (not html/css): {raw}", file=sys.stderr)
    return sorted(set(files))


def main() -> int:
    ap = argparse.ArgumentParser(description="Check muse-ai-ui button copy and overflow rules.")
    ap.add_argument("paths", nargs="+", help="HTML/CSS files or directories")
    ap.add_argument("--warn-cn", type=int, default=6, help="Chinese label warning threshold (default 6)")
    ap.add_argument("--max-cn", type=int, default=8, help="Chinese label hard limit (default 8)")
    ap.add_argument("--warn-words", type=int, default=3, help="English label warning threshold (default 3)")
    ap.add_argument("--max-words", type=int, default=4, help="English label hard limit (default 4)")
    ap.add_argument("--json", action="store_true", help="Print JSON output")
    args = ap.parse_args()

    files = collect_files(args.paths)
    if not files:
        print("No HTML/CSS files found.", file=sys.stderr)
        return 2

    rules: list[Rule] = []
    for file in files:
        if file.suffix.lower() == ".css":
            rules.extend(check_css(file))
        else:
            rules.extend(check_html(file, args))

    errors = [r for r in rules if r.level == "error"]
    warnings = [r for r in rules if r.level == "warning"]

    if args.json:
        print(
            json.dumps(
                {
                    "files": [str(f) for f in files],
                    "errors": len(errors),
                    "warnings": len(warnings),
                    "results": [r.as_dict() for r in rules],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        for rule in rules:
            print(rule)
        print(
            f"\nChecked {len(files)} file(s): {len(errors)} error(s), {len(warnings)} warning(s)."
        )

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())