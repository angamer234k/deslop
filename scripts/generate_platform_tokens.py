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

HEADER = "Generated from tokens/deslop-tokens.json by scripts/generate_platform_tokens.py. Do not edit by hand; regenerate instead."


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
        for path, value in flatten(theme["color"]):
            lines.append(f"\t{pascal('color.' + path)} = {q(value)},")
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
    }
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
