#!/usr/bin/env python3
"""Generate library/index.md from source.json manifests."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "library"
OUTPUT = LIBRARY / "index.md"
KINDS = {
    "systems": ("system", "Design systems"),
    "tokens": ("tokens", "Token collections"),
}


def load_entries() -> list[dict[str, str]]:
    entries: list[dict[str, str]] = []
    for folder, (kind, _) in KINDS.items():
        base = LIBRARY / "designs" / folder
        if not base.exists():
            continue
        for manifest in sorted(base.glob("*/source.json")):
            data = json.loads(manifest.read_text(encoding="utf-8"))
            if data.get("kind") != kind:
                raise ValueError(f"{manifest}: kind must be {kind!r}")
            required = ("name", "source_url", "license", "attribution", "status")
            missing = [key for key in required if not data.get(key)]
            if missing:
                raise ValueError(f"{manifest}: missing required fields: {', '.join(missing)}")
            entries.append({
                "name": str(data["name"]),
                "kind": kind,
                "path": manifest.parent.relative_to(LIBRARY).as_posix(),
                "source_url": str(data["source_url"]),
                "license": str(data["license"]),
                "attribution": str(data["attribution"]),
                "status": str(data["status"]),
                "notes": str(data.get("notes", "")).replace("\n", " ").strip(),
            })
    return sorted(entries, key=lambda item: (item["kind"], item["name"].casefold()))


def main() -> None:
    entries = load_entries()
    lines = [
        "# Design Library Index",
        "",
        "> Generated from source.json manifests by scripts/update_library_index.py. Do not edit by hand.",
        "",
    ]
    if not entries:
        lines.extend([
            "No design systems or token collections have been added yet. See the [library guide](README.md) before contributing.",
            "",
        ])
    else:
        for _, (kind, heading) in KINDS.items():
            group = [entry for entry in entries if entry["kind"] == kind]
            if not group:
                continue
            lines.extend([f"## {heading}", ""])
            for entry in group:
                lines.extend([
                    f"### [{entry['name']}]({entry['path']}/README.md)",
                    "",
                    f"- Source: {entry['source_url']}",
                    f"- License: {entry['license']}",
                    f"- Attribution: {entry['attribution']}",
                    f"- Review status: {entry['status']}",
                ])
                if entry["notes"]:
                    lines.append(f"- Notes: {entry['notes']}")
                lines.append("")
    OUTPUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
