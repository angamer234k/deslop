#!/usr/bin/env python3
"""Generate platform token adapters from tokens/deslop-tokens.json.

Outputs (committed to the repository, like library/index.md):
  - platforms/kotlin/jetpack-compose/DeslopTokens.kt
  - platforms/lua/deslop_tokens.lua
  - platforms/python/deslop_tokens.py

Run from the repository root: python scripts/generate_platform_tokens.py
Regenerate after changing tokens/deslop-tokens.json; do not edit outputs by hand.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKENS = ROOT / "tokens" / "deslop-tokens.json"
PALETTE_SVG = ROOT / "tokens" / "palette.svg"

HEADER = "Generated from tokens/deslop-tokens.json by scripts/generate_platform_tokens.py. Do not edit by hand; regenerate instead."

SWATCH_ORDER = [
    "bg", "surface", "surface-raised", "text", "muted", "accent", "accent-hover",
    "on-accent", "success", "warning", "danger", "border", "border-strong", "focus",
]


def relative_luminance(hex_color: str) -> float:
    value = hex_color.lstrip("#")
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def readable_text(hex_color: str) -> str:
    return "#1f2921" if relative_luminance(hex_color) > 0.4 else "#e6ebe7"


def escape_xml(value: str) -> str:
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def generate_palette_svg(themes: dict[str, dict]) -> str:
    columns = 7
    cell_w, cell_h, gap, margin, title_h = 96, 64, 12, 16, 30
    rows_per_theme = -(-len(SWATCH_ORDER) // columns)
    theme_h = title_h + rows_per_theme * (cell_h + gap) + gap
    width = margin * 2 + columns * cell_w + (columns - 1) * gap
    height = margin * 2 + len(themes) * theme_h - gap

    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="system-ui, sans-serif">',
        f"  <title>deslop design token palette</title>",
    ]
    y = margin
    for theme_name, theme in themes.items():
        parts.append(f'  <text x="{margin}" y="{y + 18}" font-size="15" font-weight="600" fill="#57606a">{escape_xml(pascal(theme_name))} theme</text>')
        y += title_h
        for index, role in enumerate(SWATCH_ORDER):
            col, row = index % columns, index // columns
            x = margin + col * (cell_w + gap)
            cy = y + row * (cell_h + gap)
            fill = theme["color"][role]
            parts.append(
                f'  <rect x="{x}" y="{cy}" width="{cell_w}" height="{cell_h}" rx="6" '
                f'fill="{fill}" stroke="rgba(0,0,0,0.18)" stroke-width="1"/>'
            )
            label_fill = readable_text(fill)
            parts.append(
                f'  <text x="{x + cell_w / 2}" y="{cy + cell_h - 24}" text-anchor="middle" '
                f'font-size="11" fill="{label_fill}">{escape_xml(role)}</text>'
            )
            parts.append(
                f'  <text x="{x + cell_w / 2}" y="{cy + cell_h - 10}" text-anchor="middle" '
                f'font-family="ui-monospace, monospace" font-size="10" fill="{label_fill}">{fill}</text>'
            )
        y += rows_per_theme * (cell_h + gap) + gap
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def snake(name: str) -> str:
    out = []
    for ch in name:
        if ch.isalnum():
            out.append(ch.lower())
        else:
            out.append("_")
    return "".join(out)


def pascal(name: str) -> str:
    parts = [p for p in name.replace("_", "-").split("-") if p]
    return "".join(p[:1].upper() + p[1:] for p in parts)


def flatten(obj: dict, prefix: str = "") -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for key, value in obj.items():
        path = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            rows.extend(flatten(value, path))
        elif isinstance(value, bool):
            continue
        else:
            rows.append((path, str(value)))
    return rows


def argb(hex_color: str) -> str:
    value = hex_color.lstrip("#")
    return f"Color(0xFF{value.upper()})"


def generate_kotlin(shared: list[tuple[str, str]], themes: dict[str, dict]) -> str:
    def escape(value: str) -> str:
        return value.replace("\\", "\\\\").replace('"', '\\"')

    lines = [
        "// " + HEADER,
        "//",
        "// Add a package line for your module. Values mirror tokens/deslop-tokens.json;",
        "// see tokens/README.md and guidelines/design-integrity.md before adopting:",
        "// this set is a starting point, and one project has one primary visual authority.",
        "import androidx.compose.animation.core.CubicBezierEasing",
        "import androidx.compose.ui.graphics.Color",
        "",
        "object DeslopTokens {",
    ]
    lines.append("    // Shared (unit-bearing values as authored; adapt units to context)")
    for path, value in shared:
        name = pascal(path.replace(".", "-"))
        if path.startswith("color."):
            continue
        if path.startswith("shadow."):
            continue
        if path.startswith("motion.easing."):
            continue
        if path in ("font.body", "font.display"):
            lines.append(f"    val {name}: String = \"{escape(value)}\"")
        elif path == "measure":
            lines.append(f"    val {name}: String = \"{value}\" // ch units; approximate in dp per font metrics")
        elif path.startswith("layout."):
            lines.append(f"    val {name}: Int = {int(float(value.rstrip('rem')) * 16)} // {value}")
        elif path.startswith("motion.duration."):
            lines.append(f"    val {name}: Int = {int(value.rstrip('ms'))} // {value}")
        elif path.startswith(("text.", "space.", "radius.", "leading.", "tracking.")):
            lines.append(f"    val {name}: Float = {float(value.rstrip('rem'))}f // {value}")
        else:
            lines.append(f"    val {name}: String = \"{escape(value)}\"")
    lines.append("")
    lines.append("    val EaseEntry = CubicBezierEasing(0f, 0f, 0.2f, 1f)")
    lines.append("    val EaseExit = CubicBezierEasing(0.4f, 0f, 1f, 1f)")
    for theme_name, theme in themes.items():
        lines.append("")
        lines.append(f"    object {pascal(theme_name)} {{")
        for path, value in flatten(theme["color"]):
            lines.append(f"        val {pascal('color-' + path)} = {argb(value)}")
        lines.append("        // shadow.raised maps to elevation/shadow per the primary visual authority;")
        lines.append(f"        // authored value: \"{theme['shadow']['raised']}\"")
        lines.append("    }")
    lines.append("}")
    return "\n".join(lines) + "\n"


def generate_lua(shared: list[tuple[str, str]], themes: dict[str, dict]) -> str:
    def q(value: str) -> str:
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'

    lines = ["--!strict", "-- " + HEADER, "--", "-- One primary visual authority per project:", "-- see guidelines/design-integrity.md before adopting this starting point.", "", "local DeslopTokens = {}", ""]
    lines.append("DeslopTokens.Shared = {")
    for path, value in shared:
        if path.startswith(("color.", "shadow.", "motion.easing.")):
            continue
        lines.append(f"\t{pascal(path.replace('.', '-'))} = {q(value)},")
    lines.append("}")
    lines.append("DeslopTokens.Shared.EaseEntry = { 0, 0, 0.2, 1 }")
    lines.append("DeslopTokens.Shared.EaseExit = { 0.4, 0, 1, 1 }")
    for theme_name, theme in themes.items():
        lines.append("")
        lines.append(f"DeslopTokens.{pascal(theme_name)} = {{")
        lines.append("\tColor = {")
        for path, value in flatten(theme["color"]):
            key = path.split(".")[-1]
            parts = key.replace("-", "_").split("_")
            lua_key = parts[0] + "".join(part[:1].upper() + part[1:] for part in parts[1:])
            lines.append(f"\t\t{lua_key} = {q(value)},")
        lines.append("\t},")
        lines.append(f"\tShadowRaised = {q(theme['shadow']['raised'])},")
        lines.append("}")
    lines.append("")
    lines.append("return DeslopTokens")
    return "\n".join(lines) + "\n"


def generate_python(shared: list[tuple[str, str]], themes: dict[str, dict]) -> str:
    lines = ['"""' + HEADER + '"""', "", "# One primary visual authority per project:", "# see guidelines/design-integrity.md before adopting this starting point.", ""]
    lines.append("SHARED = {")
    for path, value in shared:
        if path.startswith(("color.", "shadow.", "motion.easing.")):
            continue
        lines.append(f"    \"{snake(path.replace('.', '_'))}\": {json.dumps(value)},")
    lines.append("    \"ease_entry\": \"cubic-bezier(0, 0, 0.2, 1)\",")
    lines.append("    \"ease_exit\": \"cubic-bezier(0.4, 0, 1, 1)\",")
    lines.append("}")
    for theme_name, theme in themes.items():
        lines.append("")
        lines.append(f"{theme_name.upper()} = {{")
        for path, value in flatten(theme["color"]):
            lines.append(f"    \"color_{snake(path)}\": {json.dumps(value)},")
        lines.append(f"    \"shadow_raised\": {json.dumps(theme['shadow']['raised'])},")
        lines.append("}")
    lines.append("")
    lines.append(f"DEFAULT_THEME = \"{json.loads(TOKENS.read_text(encoding='utf-8'))['default_theme']}\"")
    return "\n".join(lines) + "\n"


def main() -> None:
    data = json.loads(TOKENS.read_text(encoding="utf-8"))
    shared = flatten(data["shared"])
    themes = data["themes"]
    outputs = {
        ROOT / "platforms" / "kotlin" / "jetpack-compose" / "DeslopTokens.kt": generate_kotlin(shared, themes),
        ROOT / "platforms" / "lua" / "deslop_tokens.lua": generate_lua(shared, themes),
        ROOT / "platforms" / "python" / "deslop_tokens.py": generate_python(shared, themes),
        PALETTE_SVG: generate_palette_svg(themes),
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
