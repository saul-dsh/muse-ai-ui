#!/usr/bin/env python3
"""Deterministic checks for muse-ai-ui content rules.

Requires Python 3.9+ (standard library only; tested on 3.9, 3.11 and 3.13).

Usage:
    python scripts/check_content_rules.py assets/ path/to/page.html

Exit codes:
    0  checked successfully, no active errors (warnings/exemptions allowed)
    1  one or more active errors found
    2  invalid input (missing path, unsupported file type) or no files found

Inline exemptions:
    HTML: <!-- muse-check-ignore: CODE[,CODE] | reason -->
    CSS:  /* muse-check-ignore: CODE[,CODE] | reason */
    The comment applies to rules reported on the same source line and must
    include a non-empty reason after "|". Exempted rules stay in the report.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

TOOL_NAME = "check_content_rules"
TOOL_VERSION = "2.0.0"
SCHEMA_VERSION = "2.0"
SUPPORTED_PYTHON = ">=3.9"

# Whole-row / whole-card actions: their children are titles/descriptions, not a
# compact action label. They are exempt from copy-length / punctuation / <br>
# rules, but their accessible name is still checked first.
SKIP_COPY_CLASSES = {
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
# Backwards-compatible alias for callers importing the old name.
SKIP_BUTTON_CLASSES = SKIP_COPY_CLASSES

PRIMARY_CTA_CLASSES = {"muse-btn--primary", "muse-invite__cta"}
VISUALLY_HIDDEN_CLASSES = {"sr-only", "visually-hidden", "screen-reader-text"}
IGNORE_TEXT_TAGS = {"script", "style", "svg"}
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
INPUT_BUTTON_TYPES = {"button", "submit", "reset"}

IGNORED_DIRS = {".git", "node_modules", "dist", "build", ".next", ".venv"}
SUPPORTED_SUFFIXES = {".html", ".htm", ".css"}
CN_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
EN_WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\-][A-Za-zÀ-ÖØ-öø-ÿ]+)*")
TRUNC_CLASS_RE = re.compile(r"^(?:truncate|text-ellipsis|muse-truncate|line-clamp-\d+|muse-clamp-\d+)$")
STYLE_HIDDEN_RE = re.compile(r"(?:display\s*:\s*none|visibility\s*:\s*hidden)", re.I)

HTML_IGNORE_RE = re.compile(
    r"<!--\s*muse-check-ignore\s*:\s*([A-Za-z0-9_,\s-]+?)\s*(?:\|(.*?))?\s*-->",
    re.S,
)
CSS_IGNORE_RE = re.compile(
    r"/\*\s*muse-check-ignore\s*:\s*([A-Za-z0-9_,\s-]+?)\s*(?:\|(.*?))?\s*\*/",
    re.S,
)


def norm(value: str) -> str:
    return " ".join(value.split())


class Rule:
    def __init__(self, level: str, code: str, path: Path, line: int, message: str):
        self.level = level
        self.code = code
        self.path = path
        self.line = line
        self.message = message
        self.exempted = False
        self.exemption_reason = None

    def as_dict(self) -> dict:
        return {
            "level": self.level,
            "code": self.code,
            "path": str(self.path),
            "line": self.line,
            "message": self.message,
            "exempted": self.exempted,
            "exemption_reason": self.exemption_reason,
        }

    def __str__(self) -> str:
        if self.exempted:
            return (
                f"{self.path}:{self.line}: EXEMPTED: [{self.code}] {self.message} "
                f"(reason: {self.exemption_reason})"
            )
        return f"{self.path}:{self.line}: {self.level}: [{self.code}] {self.message}"


def parse_exemptions(text: str, kind: str) -> list[dict]:
    pattern = HTML_IGNORE_RE if kind == "html" else CSS_IGNORE_RE
    entries = []
    for match in pattern.finditer(text):
        line = text.count("\n", 0, match.start()) + 1
        codes = {code.strip().upper() for code in match.group(1).split(",") if code.strip()}
        reason = (match.group(2) or "").strip()
        entries.append({"line": line, "codes": codes, "reason": reason})
    return entries


def apply_exemptions(rules: list[Rule], exemptions_by_path: dict[Path, list[dict]]) -> list[Rule]:
    extra: list[Rule] = []
    for path, entries in exemptions_by_path.items():
        for entry in entries:
            if not entry["reason"]:
                extra.append(
                    Rule(
                        "error",
                        "EXEMPTION_REASON_MISSING",
                        path,
                        entry["line"],
                        "muse-check-ignore 注释必须用 | 写明豁免理由",
                    )
                )
                continue
            for rule in rules:
                if (
                    rule.path == path
                    and rule.line == entry["line"]
                    and rule.code in entry["codes"]
                    and not rule.exempted
                ):
                    rule.exempted = True
                    rule.exemption_reason = entry["reason"]
    return rules + extra


class ContentParser(HTMLParser):
    def __init__(self, path: Path, args: argparse.Namespace, rules: list[Rule]):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.args = args
        self.rules = rules
        self.buttons: list[dict] = []
        self.stack: list[dict] = []
        self.open_btns: list[dict] = []
        self.open_ids: list[dict] = []
        self.id_text: dict[str, str] = {}
        self.id_seen: set[str] = set()
        self.ignore_depth = 0
        self.vis_hidden_depth = 0
        self.acc_hidden_depth = 0

    def _add(self, level: str, code: str, line: int, message: str) -> None:
        self.rules.append(Rule(level, code, self.path, line, message))

    @staticmethod
    def _attr_map(attrs: list[tuple[str, str | None]]) -> dict[str, str]:
        return {key.lower(): ("" if value is None else value) for key, value in attrs}

    def _new_record(
        self,
        line: int,
        attrs: dict[str, str],
        classes: set[str],
        kind: str,
        value_parts: list[str] | None = None,
    ) -> dict:
        parts = list(value_parts or [])
        return {
            "line": line,
            "attrs": attrs,
            "classes": classes,
            "text_parts": list(parts),
            "visible_parts": list(parts),
            "descendant_classes": set(),
            "has_br": False,
            "kind": kind,
        }

    def _check_missing_alt(self, tag: str, attrs: dict[str, str], line: int) -> None:
        if tag == "img":
            if "alt" not in attrs:
                self._add("error", "IMG_ALT_MISSING", line, "<img> 缺少 alt 属性（装饰图请用 alt=\"\"）")
        elif tag == "input" and attrs.get("type", "text").strip().lower() == "image":
            if "alt" not in attrs:
                self._add("error", "IMG_ALT_MISSING", line, "<input type=\"image\"> 缺少 alt 属性")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._start(tag.lower(), attrs, self_closing=False)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._start(tag.lower(), attrs, self_closing=True)

    def _start(self, tag: str, raw_attrs: list[tuple[str, str | None]], self_closing: bool) -> None:
        attrs = self._attr_map(raw_attrs)
        classes = set(attrs.get("class", "").split())
        line = self.getpos()[0]

        self._check_missing_alt(tag, attrs, line)

        if tag in IGNORE_TEXT_TAGS:
            frame = {
                "tag": tag,
                "ignore": True,
                "ignore_prev": self.ignore_depth,
                "vis_prev": self.vis_hidden_depth,
                "acc_prev": self.acc_hidden_depth,
            }
            self.ignore_depth += 1
            if not self_closing:
                self.stack.append(frame)
            else:
                self.ignore_depth = frame["ignore_prev"]
            return

        if self.ignore_depth > 0:
            return

        if tag == "br":
            if self.open_btns and self.vis_hidden_depth == 0:
                self.open_btns[-1]["has_br"] = True
            return

        if self.open_btns:
            for record in self.open_btns:
                record["descendant_classes"].update(classes)

        input_type = attrs.get("type", "text").strip().lower() if tag == "input" else ""
        is_button = tag == "button" or attrs.get("role", "").strip().lower() == "button"
        if tag == "input" and input_type in INPUT_BUTTON_TYPES:
            value = attrs.get("value", "")
            record = self._new_record(line, attrs, classes, "input", [value] if value else [])
            self.buttons.append(record)
            return

        if tag in VOID_TAGS:
            return

        if self_closing and not is_button:
            return

        frame = {
            "tag": tag,
            "ignore": False,
            "ignore_prev": self.ignore_depth,
            "vis_prev": self.vis_hidden_depth,
            "acc_prev": self.acc_hidden_depth,
        }

        id_value = attrs.get("id", "").strip()
        if id_value:
            id_entry = {"id": id_value, "parts": []}
            frame["id_entry"] = id_entry
            self.open_ids.append(id_entry)

        if is_button:
            record = self._new_record(line, attrs, classes, "button" if tag == "button" else "role_button")
            frame["btn"] = record
            self.open_btns.append(record)

        has_hidden_attr = "hidden" in attrs
        aria_hidden = attrs.get("aria-hidden", "").strip().lower() == "true"
        style_hidden = bool(STYLE_HIDDEN_RE.search(attrs.get("style", "")))
        sr_only = bool(classes & VISUALLY_HIDDEN_CLASSES)
        if has_hidden_attr or aria_hidden or style_hidden or sr_only:
            self.vis_hidden_depth += 1
        if has_hidden_attr or aria_hidden or style_hidden:
            self.acc_hidden_depth += 1

        if not self_closing:
            self.stack.append(frame)
        else:
            self._finish_frame(frame)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        index = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                index = i
                break
        if index is None:
            return
        popped = self.stack[index:]
        del self.stack[index:]
        for frame in reversed(popped):
            self._finish_frame(frame)

    def _finish_frame(self, frame: dict) -> None:
        self.ignore_depth = frame["ignore_prev"]
        self.vis_hidden_depth = frame["vis_prev"]
        self.acc_hidden_depth = frame["acc_prev"]
        record = frame.get("btn")
        if record is not None:
            if record in self.open_btns:
                self.open_btns.remove(record)
            self.buttons.append(record)
        id_entry = frame.get("id_entry")
        if id_entry is not None:
            if id_entry in self.open_ids:
                self.open_ids.remove(id_entry)
            self.id_seen.add(id_entry["id"])
            self.id_text[id_entry["id"]] = norm("".join(id_entry["parts"]))

    def handle_data(self, data: str) -> None:
        if self.ignore_depth > 0:
            return
        for id_entry in self.open_ids:
            id_entry["parts"].append(data)
        if not self.open_btns:
            return
        record = self.open_btns[-1]
        if self.acc_hidden_depth == 0:
            record["text_parts"].append(data)
        if self.vis_hidden_depth == 0:
            record["visible_parts"].append(data)

    def finish(self) -> None:
        for frame in reversed(self.stack):
            self._finish_frame(frame)
        self.stack.clear()
        self.evaluate_buttons()

    def evaluate_buttons(self) -> None:
        for btn in sorted(self.buttons, key=lambda item: item["line"]):
            self._evaluate_button(btn)

    def _evaluate_button(self, btn: dict) -> None:
        attrs = btn["attrs"]
        classes = btn["classes"]
        line = btn["line"]

        visible_text = norm("".join(btn["visible_parts"]))
        accessible_text = norm("".join(btn["text_parts"]))
        aria_label = attrs.get("aria-label", "").strip()
        labelledby_raw = attrs.get("aria-labelledby", "").strip()

        labelledby_text = ""
        dangling_ids: list[str] = []
        if labelledby_raw:
            label_parts = []
            for target_id in labelledby_raw.split():
                if target_id not in self.id_seen:
                    dangling_ids.append(target_id)
                    continue
                target_text = self.id_text.get(target_id, "").strip()
                if target_text:
                    label_parts.append(target_text)
                else:
                    dangling_ids.append(target_id)
            if not dangling_ids:
                labelledby_text = norm(" ".join(label_parts))

        if dangling_ids:
            self._add(
                "error",
                "ARIA_LABELLEDBY_DANGLING",
                line,
                "aria-labelledby 指向不存在或没有文本的 ID："
                + ", ".join(dangling_ids),
            )

        accessible_name = aria_label or labelledby_text or accessible_text
        if not accessible_name:
            if not dangling_ids:
                self._add(
                    "error",
                    "ICON_NAME",
                    line,
                    "仅图标按钮缺少可访问名称：请提供 aria-label 或有效的 aria-labelledby",
                )
            return

        # Whole-row / whole-card actions still need a name, but their inner
        # title/description text is not a compact button label.
        if classes & SKIP_COPY_CLASSES:
            return

        if btn["has_br"]:
            self._add("error", "BUTTON_BR", line, "按钮标签内禁止 <br> 手动换行")

        if visible_text:
            cn_count = len(CN_RE.findall(visible_text))
            en_words = len(EN_WORD_RE.findall(visible_text))

            if cn_count > self.args.max_cn:
                self._add(
                    "error",
                    "BUTTON_LABEL_LONG",
                    line,
                    f"按钮中文文案 {cn_count} 字，超过硬上限 {self.args.max_cn} 字：{visible_text!r}",
                )
            elif cn_count > self.args.warn_cn:
                self._add(
                    "warning",
                    "BUTTON_LABEL_WARN",
                    line,
                    f"按钮中文文案 {cn_count} 字，建议不超过 {self.args.warn_cn} 字：{visible_text!r}",
                )

            if en_words > self.args.max_words:
                self._add(
                    "error",
                    "BUTTON_LABEL_LONG",
                    line,
                    f"按钮英文文案 {en_words} 词，超过硬上限 {self.args.max_words} 词：{visible_text!r}",
                )
            elif en_words > self.args.warn_words:
                self._add(
                    "warning",
                    "BUTTON_LABEL_WARN",
                    line,
                    f"按钮英文文案 {en_words} 词，建议不超过 {self.args.warn_words} 词：{visible_text!r}",
                )

            terminal = re.search(r"[。！？!?]$", visible_text)
            if not terminal and visible_text.endswith(".") and not visible_text.endswith("..."):
                terminal = re.search(r"\.$", visible_text)
            if terminal:
                self._add("warning", "BUTTON_PUNCT", line, f"按钮标签不加句末标点：{visible_text!r}")

        style = attrs.get("style", "")
        has_wrap = "muse-btn--wrap" in classes
        if re.search(r"white-space\s*:\s*normal", style, re.I) and not has_wrap:
            self._add(
                "error",
                "BUTTON_WHITE_SPACE",
                line,
                "按钮声明了 white-space: normal，但没有使用 .muse-btn--wrap 显式例外",
            )

        all_classes = classes | btn["descendant_classes"]
        trunc_classes = sorted(c for c in all_classes if TRUNC_CLASS_RE.match(c))
        if trunc_classes and classes & PRIMARY_CTA_CLASSES:
            self._add(
                "error",
                "PRIMARY_CTA_TRUNCATE",
                line,
                f"主 CTA 不允许省略/截断类：{', '.join(trunc_classes)}",
            )


def check_html(path: Path, args: argparse.Namespace, text: str | None = None) -> list[Rule]:
    rules: list[Rule] = []
    if text is None:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            return [Rule("error", "PARSE_ERROR", path, 0, f"无法读取 HTML：{exc}")]
    parser = ContentParser(path, args, rules)
    try:
        parser.feed(text)
        parser.close()
        parser.finish()
    except Exception as exc:  # pragma: no cover - defensive
        rules.append(Rule("error", "PARSE_ERROR", path, 0, f"无法解析 HTML：{exc}"))
    return rules


def _strip_css_comments(text: str) -> str:
    def replace(match: re.Match[str]) -> str:
        return "".join("\n" if ch == "\n" else " " for ch in match.group(0))

    return re.sub(r"/\*.*?\*/", replace, text, flags=re.S)


def _iter_css_blocks(text: str) -> list[tuple[str, str, int]]:
    """Return (selector_list, declarations, selector_line) in source order."""
    clean = _strip_css_comments(text)
    blocks: list[tuple[str, str, int]] = []
    frames: list[dict] = []
    buf: list[str] = []
    buf_start: int | None = None
    i = 0
    while i < len(clean):
        ch = clean[i]
        if ch == "{":
            raw_sel = "".join(buf)
            sel = raw_sel.strip()
            leading = len(raw_sel) - len(raw_sel.lstrip())
            line = clean.count("\n", 0, (buf_start or i) + leading) + 1
            buf = []
            buf_start = None
            if sel.startswith("@"):
                frames.append({"kind": "at"})
            else:
                frames.append({"kind": "rule", "selector": sel, "start": i + 1, "line": line})
            i += 1
        elif ch == "}":
            if frames:
                frame = frames.pop()
                if frame["kind"] == "rule":
                    blocks.append((frame["selector"], clean[frame["start"]:i], frame["line"]))
            buf = []
            buf_start = None
            i += 1
        else:
            top_is_rule = bool(frames and frames[-1]["kind"] == "rule")
            if not top_is_rule:
                if buf_start is None:
                    buf_start = i
                buf.append(ch)
            i += 1
    return blocks


def check_css(path: Path, text: str | None = None) -> list[Rule]:
    rules: list[Rule] = []
    if text is None:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            return [Rule("error", "PARSE_ERROR", path, 0, f"无法读取 CSS：{exc}")]
    base_seen = False
    first_line = 1
    declarations: list[tuple[int, str, bool]] = []

    for selector_list, content, line in _iter_css_blocks(text):
        selectors = [part.strip() for part in selector_list.split(",")]
        if ".muse-btn" not in selectors:
            continue
        if not base_seen:
            base_seen = True
            first_line = line
        for match in re.finditer(r"white-space\s*:\s*([^;{}]+)", content, re.I):
            raw = match.group(1).strip()
            important = bool(re.search(r"!important\s*$", raw, re.I))
            value = re.sub(r"!important\s*$", "", raw, flags=re.I).strip().lower()
            declarations.append((line, value, important))

    if not base_seen:
        return rules

    last_normal: tuple[int, str] | None = None
    last_important: tuple[int, str] | None = None
    for line, value, important in declarations:
        if important:
            last_important = (line, value)
        else:
            last_normal = (line, value)

    effective = last_important or last_normal
    if effective is None:
        rules.append(
            Rule("error", "CSS_NOWRAP", path, first_line, "CSS 中 .muse-btn 未声明 white-space: nowrap")
        )
        return rules

    line, value = effective
    if (value.split()[0] if value else "") != "nowrap":
        rules.append(
            Rule(
                "error",
                "CSS_NOWRAP",
                path,
                line,
                f"CSS 中 .muse-btn 最终生效的 white-space 不是 nowrap，而是 {value or '空值'!r}",
            )
        )
    return rules


def is_ignored(path: Path) -> bool:
    return any(part in IGNORED_DIRS for part in path.parts)


def collect_files(targets: list[str]) -> tuple[list[Path], list[dict]]:
    files: set[Path] = set()
    invalid: list[dict] = []
    for raw in targets:
        p = Path(raw)
        if p.is_dir():
            for ext in SUPPORTED_SUFFIXES:
                for file in p.rglob(f"*{ext}"):
                    if file.is_file() and not is_ignored(file):
                        files.add(file)
        elif p.is_file():
            if p.suffix.lower() in SUPPORTED_SUFFIXES:
                files.add(p)
            else:
                invalid.append({"path": raw, "reason": "unsupported_extension"})
        elif p.exists():
            invalid.append({"path": raw, "reason": "unsupported_path_type"})
        else:
            invalid.append({"path": raw, "reason": "not_found"})
    return sorted(files), invalid


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check muse-ai-ui button copy and overflow rules.")
    ap.add_argument("paths", nargs="+", help="HTML/CSS files or directories")
    ap.add_argument("--warn-cn", type=int, default=6, help="Chinese label warning threshold (default 6)")
    ap.add_argument("--max-cn", type=int, default=8, help="Chinese label hard limit (default 8)")
    ap.add_argument("--warn-words", type=int, default=3, help="English label warning threshold (default 3)")
    ap.add_argument("--max-words", type=int, default=4, help="English label hard limit (default 4)")
    ap.add_argument("--json", action="store_true", help="Print JSON output")
    ap.add_argument("--version", action="version", version=f"{TOOL_NAME} {TOOL_VERSION}")
    args = ap.parse_args(argv)

    files, invalid_inputs = collect_files(args.paths)
    if not files and not invalid_inputs:
        invalid_inputs.append({"path": "(inputs)", "reason": "no_supported_files_found"})

    rules: list[Rule] = []
    exemptions_by_path: dict[Path, list[dict]] = {}
    for file in files:
        suffix = file.suffix.lower()
        try:
            text = file.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            rules.append(Rule("error", "PARSE_ERROR", file, 0, f"无法读取文件：{exc}"))
            continue
        if suffix == ".css":
            exemptions_by_path[file] = parse_exemptions(text, "css")
            rules.extend(check_css(file, text=text))
        else:
            exemptions_by_path[file] = parse_exemptions(text, "html")
            rules.extend(check_html(file, args, text=text))

    rules = apply_exemptions(rules, exemptions_by_path)
    rules.sort(key=lambda r: (str(r.path), r.line, r.code, r.message))

    errors = [r for r in rules if not r.exempted and r.level == "error"]
    warnings = [r for r in rules if not r.exempted and r.level == "warning"]
    exempted = [r for r in rules if r.exempted]
    exit_code = 2 if invalid_inputs else (1 if errors else 0)

    if args.json:
        print(
            json.dumps(
                {
                    "schema_version": SCHEMA_VERSION,
                    "tool": {
                        "name": TOOL_NAME,
                        "version": TOOL_VERSION,
                        "supported_python": SUPPORTED_PYTHON,
                    },
                    "ok": exit_code == 0,
                    "exit_code": exit_code,
                    "files": [str(f) for f in files],
                    "invalid_inputs": invalid_inputs,
                    "errors": len(errors),
                    "warnings": len(warnings),
                    "exempted": len(exempted),
                    "results": [r.as_dict() for r in rules],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        for item in invalid_inputs:
            print(f"invalid input: {item['path']} ({item['reason']})", file=sys.stderr)
        for rule in rules:
            print(rule)
        print(
            f"\nChecked {len(files)} file(s): {len(errors)} error(s), "
            f"{len(warnings)} warning(s), {len(exempted)} exempted."
        )

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())