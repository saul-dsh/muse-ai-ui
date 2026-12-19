#!/usr/bin/env python3
"""Generate and verify design token artifacts from tokens/tokens.json.

The JSON file is the single source of truth for:
  - assets/muse-tokens.css
  - README.md core token table (between TOKENS:core markers, English labels)
  - README.zh-CN.md core token table (between TOKENS:core markers, Chinese labels)
  - generated tables in references/tokens.md (TOKENS:* markers)

Usage:
    python scripts/sync_tokens.py          # regenerate artifacts in place
    python scripts/sync_tokens.py --check  # exit 1 if any generated file is stale

Requires Python 3.9+ (standard library only).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

TOOL_VERSION = "1.1.0"
SCHEMA_VERSION = 1
VAR_RE = re.compile(r"var\(\s*(--[A-Za-z0-9-]+)\s*(?:,\s*([^()]*))?\)")
MARKER_START = re.compile(r"<!--\s*TOKENS:([a-z0-9_]+):start[^>]*-->")
MARKER_END = re.compile(r"<!--\s*TOKENS:([a-z0-9_]+):end\s*-->")


class TokenError(ValueError):
    pass


def load_tokens(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA_VERSION:
        raise TokenError(f"Unsupported token schema: {data.get('schema')!r} (expected {SCHEMA_VERSION})")
    root_vars, dark_vars = collect_scopes(data)
    doc_tables = data.get("doc_tables", {})
    for table_name in ("core_readme", "semantic", "chat"):
        for row in doc_tables.get(table_name, []):
            token = row["token"] if isinstance(row, dict) else row
            if token not in root_vars:
                raise TokenError(f"{table_name}: unknown token {token!r}")
    for row in doc_tables.get("core_readme", []):
        if not str(row.get("label_en", "")).strip():
            raise TokenError(f"core_readme: missing English label for {row.get('token')!r}")
    for token in doc_tables.get("accent", []):
        if token not in root_vars:
            raise TokenError(f"accent: unknown token {token!r}")
    for token in doc_tables.get("shadows", []):
        if token not in root_vars:
            raise TokenError(f"shadows: unknown token {token!r}")
    for group in data.get("root", []) + data.get("dark", []):
        if not group.get("group"):
            raise TokenError("Token group is missing a name")
        for name, value in group.get("vars", {}).items():
            if not name.startswith("--") or not str(value).strip():
                raise TokenError(f"Invalid token declaration: {name!r}: {value!r}")
    for name in dark_vars:
        if name not in root_vars:
            raise TokenError(f"Dark token {name!r} is not defined in root groups")
    return data


def collect_scopes(data: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    root_vars: dict[str, str] = {}
    dark_vars: dict[str, str] = {}
    for group in data.get("root", []):
        for name, value in group.get("vars", {}).items():
            if name in root_vars:
                raise TokenError(f"Duplicate root token: {name}")
            root_vars[name] = str(value)
    for group in data.get("dark", []):
        for name, value in group.get("vars", {}).items():
            if name in dark_vars:
                raise TokenError(f"Duplicate dark token: {name}")
            dark_vars[name] = str(value)
    return root_vars, dark_vars


def _resolve_value(
    name: str,
    theme: str,
    root_vars: dict[str, str],
    dark_vars: dict[str, str],
    stack: tuple[str, ...] = (),
) -> str:
    if name in stack:
        chain = " -> ".join(stack + (name,))
        raise TokenError(f"Circular token reference: {chain}")
    raw = dark_vars.get(name) if theme == "dark" else None
    if raw is None:
        raw = root_vars.get(name)
    if raw is None:
        raise TokenError(f"Unknown token {name!r} while resolving {theme} value")
    return _expand_vars(raw, theme, root_vars, dark_vars, stack + (name,))


def _expand_vars(
    raw: str,
    theme: str,
    root_vars: dict[str, str],
    dark_vars: dict[str, str],
    stack: tuple[str, ...],
) -> str:
    value = raw
    for _ in range(40):
        match = VAR_RE.search(value)
        if not match:
            break
        ref, fallback = match.group(1), match.group(2)
        if ref in dark_vars or ref in root_vars:
            replacement = _resolve_value(ref, theme, root_vars, dark_vars, stack)
        elif fallback is not None and fallback.strip():
            replacement = fallback.strip()
        else:
            raise TokenError(f"Unknown token reference {ref!r} in {raw!r}")
        value = value[: match.start()] + replacement + value[match.end():]
    if "var(" in value:
        raise TokenError(f"Unresolved var() in {raw!r}")
    return " ".join(value.split())


def resolve_tokens(data: dict[str, Any]) -> tuple[dict[str, str], dict[str, str]]:
    root_vars, dark_vars = collect_scopes(data)
    light = {name: _resolve_value(name, "light", root_vars, dark_vars) for name in root_vars}
    dark = {name: _resolve_value(name, "dark", root_vars, dark_vars) for name in root_vars}
    return light, dark


def render_css(data: dict[str, Any]) -> str:
    meta = data.get("meta", {})
    lines = [
        "/* ==========================================================================",
        f"   {meta.get('title', 'Muse design tokens')} — {meta.get('source_date', '')}",
        "   Generated from tokens/tokens.json by scripts/sync_tokens.py; do not edit by hand.",
        f"   {meta.get('note', '')}",
        "   ========================================================================== */",
        "",
        ":root {",
    ]
    for group in data.get("root", []):
        lines.append(f"  /* ---- {group['group']} ---- */")
        for name, value in group.get("vars", {}).items():
            lines.append(f"  {name}: {value};")
        lines.append("")
    lines.append("  color-scheme: light;")
    lines.append("}")
    lines.append("")
    lines.append('.dark, [data-theme="dark"] {')
    for group in data.get("dark", []):
        lines.append(f"  /* ---- {group['group']} ---- */")
        for name, value in group.get("vars", {}).items():
            lines.append(f"  {name}: {value};")
        lines.append("")
    lines.append("  color-scheme: dark;")
    lines.append("}")
    lines.append("")
    lines.append("/* typography utilities（原站 text-* 令牌） */")
    utilities = data.get("utilities", [])
    pad = max((len(item["selector"]) for item in utilities), default=0)
    for item in utilities:
        props = " ".join(f"{prop}: {val};" for prop, val in item.get("decls", {}).items())
        lines.append(f"{item['selector'].ljust(pad)} {{ {props} }}")
    return "\n".join(lines) + "\n"


def _cell(value: Any) -> str:
    return str(value).replace("|", "\\|")


def render_table(headers: list[str], rows: list[list[Any]]) -> str:
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for row in rows:
        lines.append("| " + " | ".join(_cell(cell) for cell in row) + " |")
    return "\n".join(lines)


def render_core_table(data: dict[str, Any], lang: str = "zh") -> str:
    light, dark = resolve_tokens(data)
    rows = []
    for row in data["doc_tables"]["core_readme"]:
        token = row["token"]
        label = row.get("label_en", row["label"]) if lang == "en" else row["label"]
        rows.append([f"{label} · `{token}`", f"`{light[token]}`", f"`{dark[token]}`"])
    headers = ["Token", "Light", "Dark"] if lang == "en" else ["令牌", "浅色", "深色"]
    return render_table(headers, rows)


def render_semantic_table(data: dict[str, Any]) -> str:
    light, dark = resolve_tokens(data)
    rows = []
    for row in data["doc_tables"]["semantic"]:
        token = row["token"]
        rows.append([f"`{token}`", f"`{light[token]}`", f"`{dark[token]}`", row.get("note", "")])
    return render_table(["语义令牌", "浅色 `.light`", "深色 `.dark`", "说明"], rows)


def render_accent_table(data: dict[str, Any]) -> str:
    light, dark = resolve_tokens(data)
    rows = [[f"`{token}`", f"`{light[token]}`", f"`{dark[token]}`"] for token in data["doc_tables"]["accent"]]
    return render_table(["令牌", "浅色", "深色"], rows)


def render_chat_table(data: dict[str, Any]) -> str:
    light, dark = resolve_tokens(data)
    rows = []
    for row in data["doc_tables"]["chat"]:
        token = row["token"]
        rows.append([f"`{token}`", f"`{light[token]}`", f"`{dark[token]}`", row.get("note", "")])
    return render_table(["令牌", "浅色", "深色", "说明"], rows)


def render_shadows_table(data: dict[str, Any]) -> str:
    root_vars, _ = collect_scopes(data)
    rows = [[f"`{token}`", f"`{root_vars[token]}`"] for token in data["doc_tables"]["shadows"]]
    return render_table(["令牌", "值"], rows)


def render_greys_table(data: dict[str, Any]) -> str:
    root_vars, _ = collect_scopes(data)
    preferred = ["--off-white", "--white", "--black"]
    grey_names = sorted(
        (name for name in root_vars if re.match(r"^--ai-gray-\d{3,4}$", name)),
        key=lambda name: int(name.rsplit("-", 1)[1]),
        reverse=True,
    )
    names = preferred + grey_names
    per_col = math.ceil(len(names) / 3)
    cols = [names[i * per_col:(i + 1) * per_col] for i in range(3)]
    rows = []
    for row_index in range(per_col):
        cells = []
        for col in cols:
            if row_index < len(col):
                name = col[row_index]
                cells.extend([f"`{name}`", f"`{root_vars[name]}`"])
            else:
                cells.extend(["", ""])
        rows.append(cells)
    return render_table(["令牌", "值", "令牌", "值", "令牌", "值"], rows)


def render_alpha_greys_table(data: dict[str, Any]) -> str:
    return render_table(["令牌", "值", "用途"], data["doc_tables"].get("alpha_greys", []))


def render_hue_bullets(data: dict[str, Any]) -> str:
    return "\n".join(data["doc_tables"].get("hue_bullets", []))


def render_type_scale_table(data: dict[str, Any]) -> str:
    return render_table(
        ["类", "字号/行高", "字重", "典型用途"],
        data["doc_tables"].get("type_scale", []),
    )


def replace_marked(text: str, block: str, body: str) -> str:
    starts = list(MARKER_START.finditer(text))
    ends = list(MARKER_END.finditer(text))
    start_matches = [m for m in starts if m.group(1) == block]
    end_matches = [m for m in ends if m.group(1) == block]
    if len(start_matches) != 1 or len(end_matches) != 1:
        raise TokenError(
            f"Expected exactly one start/end marker pair for TOKENS:{block}, "
            f"got {len(start_matches)} start and {len(end_matches)} end"
        )
    start, end = start_matches[0], end_matches[0]
    if end.start() < start.end():
        raise TokenError(f"TOKENS:{block} end marker appears before start marker")
    before = text[: start.end()]
    after = text[end.start():]
    return before + "\n\n" + body.strip("\n") + "\n\n" + after


def build_outputs(root: Path) -> dict[str, str]:
    data = load_tokens(root / "tokens" / "tokens.json")
    outputs: dict[str, str] = {}
    outputs["assets/muse-tokens.css"] = render_css(data)

    readme_en_path = root / "README.md"
    readme_en = readme_en_path.read_text(encoding="utf-8")
    outputs["README.md"] = replace_marked(readme_en, "core", render_core_table(data, "en"))

    readme_zh_path = root / "README.zh-CN.md"
    readme_zh = readme_zh_path.read_text(encoding="utf-8")
    outputs["README.zh-CN.md"] = replace_marked(readme_zh, "core", render_core_table(data, "zh"))

    doc_path = root / "references" / "tokens.md"
    doc = doc_path.read_text(encoding="utf-8")
    block_renderers = {
        "greys": render_greys_table,
        "alpha_greys": render_alpha_greys_table,
        "hues": render_hue_bullets,
        "semantic": render_semantic_table,
        "accent": render_accent_table,
        "chat": render_chat_table,
        "shadows": render_shadows_table,
        "type_scale": render_type_scale_table,
    }
    for block, renderer in block_renderers.items():
        doc = replace_marked(doc, block, renderer(data))
    outputs["references/tokens.md"] = doc
    return outputs


def write_outputs(root: Path, outputs: dict[str, str]) -> list[str]:
    changed = []
    for rel, expected in outputs.items():
        path = root / rel
        actual = path.read_text(encoding="utf-8") if path.exists() else ""
        if actual.replace("\r\n", "\n") == expected:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(expected)
        changed.append(rel)
    return changed


def check_outputs(root: Path, outputs: dict[str, str]) -> list[str]:
    stale = []
    for rel, expected in outputs.items():
        path = root / rel
        actual = path.read_text(encoding="utf-8") if path.exists() else ""
        if actual.replace("\r\n", "\n") != expected:
            stale.append(rel)
    return stale


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate or verify Muse design token artifacts.")
    parser.add_argument("--check", action="store_true", help="Exit 1 if generated files are out of date")
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parents[1]),
        help="Repository root (defaults to the parent of scripts/)",
    )
    parser.add_argument("--version", action="version", version=f"sync_tokens {TOOL_VERSION}")
    args = parser.parse_args(argv)
    root = Path(args.root)

    try:
        outputs = build_outputs(root)
    except (TokenError, json.JSONDecodeError, OSError) as exc:
        print(f"sync_tokens error: {exc}", file=sys.stderr)
        return 2

    if args.check:
        stale = check_outputs(root, outputs)
        if stale:
            print("Token artifacts are out of date; run `python scripts/sync_tokens.py`.", file=sys.stderr)
            for rel in stale:
                print(f"  stale: {rel}", file=sys.stderr)
            return 1
        print("Token artifacts are in sync with tokens/tokens.json.")
        return 0

    changed = write_outputs(root, outputs)
    if changed:
        for rel in changed:
            print(f"updated: {rel}")
    else:
        print("Token artifacts already in sync.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())