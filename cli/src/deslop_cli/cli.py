"""Command-line entry point for DeSlop."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from . import __version__

CONFIG_DIR = ".deslop"
CONFIG_FILE = "config.json"
SOURCE_EXTENSIONS = {
    ".css", ".scss", ".sass", ".html", ".htm", ".js", ".jsx",
    ".ts", ".tsx", ".vue", ".svelte",
}
SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv", "node_modules",
    "dist", "build", "coverage", ".next", ".nuxt", ".deslop",
}
MAX_FILE_BYTES = 1_000_000

# These signatures are intentionally specific. A match is a lead to review,
# not proof that a dependency is actively supplying the rendered UI.
SOURCE_MARKERS = {
    "material-3": re.compile(r"@material/web|--md-sys-|md\.sys\.color", re.I),
    "fluent-2": re.compile(r"@fluentui/|--fluent-", re.I),
    "carbon": re.compile(r"@carbon/|--cds-", re.I),
    "primer": re.compile(r"@primer/|--primer-", re.I),
    "radix": re.compile(r"@radix-ui/colors|--radix-", re.I),
    "bootstrap": re.compile(r"bootstrap(?:\.min)?\.css|--bs-", re.I),
    "mui": re.compile(r"@mui/|--mui-", re.I),
    "chakra": re.compile(r"@chakra-ui/|--chakra-", re.I),
}


def config_path(project_dir: Path) -> Path:
    return project_dir / CONFIG_DIR / CONFIG_FILE


def command_init(args: argparse.Namespace) -> int:
    project_dir = Path(args.project_dir).resolve()
    target = config_path(project_dir)
    if target.exists() and not args.force:
        print(f"Already initialized: {target}")
        print("Use --force to replace the existing config.")
        return 1

    config = {
        "version": 1,
        "primary_authority": args.authority,
        "allowed_sources": [],
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"Initialized DeSlop project: {target}")
    if not args.authority:
        print("No primary authority selected yet; set one in .deslop/config.json.")
    return 0


def load_config(project_dir: Path) -> tuple[dict | None, str | None]:
    path = config_path(project_dir)
    if not path.is_file():
        return None, "No DeSlop config found. Run 'deslop init' first."
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return None, f"Could not read {path}: {exc}"
    if not isinstance(data, dict) or data.get("version") != 1:
        return None, "Invalid DeSlop config: expected an object with version 1."
    allowed = data.get("allowed_sources", [])
    if not isinstance(allowed, list) or not all(isinstance(item, str) for item in allowed):
        return None, "Invalid DeSlop config: allowed_sources must be an array of strings."
    authority = data.get("primary_authority")
    if authority is not None and not isinstance(authority, str):
        return None, "Invalid DeSlop config: primary_authority must be a string or null."
    return data, None


def iter_source_files(root: Path):
    for current, dirs, filenames in os.walk(root):
        dirs[:] = [name for name in dirs if name not in SKIP_DIRS]
        for filename in filenames:
            path = Path(current) / filename
            if path.suffix.lower() not in SOURCE_EXTENSIONS:
                continue
            try:
                if path.stat().st_size <= MAX_FILE_BYTES:
                    yield path
            except OSError:
                continue


def detect_sources(root: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for path in iter_source_files(root):
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for source, marker in SOURCE_MARKERS.items():
            if marker.search(content):
                found.setdefault(source, []).append(path.relative_to(root).as_posix())
    return found


def command_audit(args: argparse.Namespace) -> int:
    project_dir = Path(args.project_dir).resolve()
    config, error = load_config(project_dir)
    if error:
        print(f"ERROR: {error}")
        return 1

    authority = config.get("primary_authority")
    allowed = set(config.get("allowed_sources", []))
    detected = detect_sources(project_dir)
    print(f"DeSlop audit — {project_dir}")
    if not authority:
        print("NOTE: No primary_authority is configured.")
    else:
        print(f"Primary authority: {authority}")

    if not detected:
        print("No recognized design-system token markers found in scanned source files.")
        print("This is not a visual-design or accessibility certification.")
        return 0

    conflicts = sorted(source for source in detected if source != authority and source not in allowed) if authority else (sorted(detected) if len(detected) > 1 else [])
    for source in sorted(detected):
        files = ", ".join(sorted(set(detected[source]))[:3])
        extra = len(set(detected[source])) - 3
        suffix = f" (+{extra} more)" if extra > 0 else ""
        status = "primary" if source == authority else ("allowed" if source in allowed else "additional")
        print(f"- {source} [{status}]: {files}{suffix}")

    if conflicts:
        print("\nWARNING: Multiple or unexpected design-system sources may be mixed.")
        print("Review these matches and document intentional extensions in allowed_sources.")
        print("The scanner uses source markers; it does not prove that tokens are applied together.")
        return 1

    if not authority and detected:
        print("\nWARNING: Choose a primary_authority in .deslop/config.json to make this audit meaningful.")
        return 1
    print("\nNo unapproved design-system source markers detected.")
    return 0


def find_deslop_root(start: Path) -> Path | None:
    for candidate in (start, *start.parents):
        if (candidate / "scripts" / "generate_platform_tokens.py").is_file() and (
            candidate / "tokens" / "deslop-tokens.json"
        ).is_file():
            return candidate
    return None


def command_tokens_generate(args: argparse.Namespace) -> int:
    root = Path(args.repo).resolve() if args.repo else find_deslop_root(Path.cwd().resolve())
    if root is None:
        print("ERROR: DeSlop checkout not found. Run inside the repository or pass --repo PATH.")
        return 1
    script = root / "scripts" / "generate_platform_tokens.py"
    if not script.is_file():
        print(f"ERROR: Token generator not found: {script}")
        return 1
    print(f"Generating platform tokens from {root}")
    return subprocess.run([sys.executable, str(script)], cwd=root, check=False).returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="deslop",
        description="Practical design-system checks and token tooling.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    init_parser = commands.add_parser("init", help="initialize DeSlop in the current project")
    init_parser.add_argument("--project-dir", default=".", help="project directory (default: current directory)")
    init_parser.add_argument("--authority", help="primary design authority, e.g. material-3")
    init_parser.add_argument("--force", action="store_true", help="replace an existing config")
    init_parser.set_defaults(handler=command_init)

    audit_parser = commands.add_parser("audit", help="check for likely mixed design-system sources")
    audit_parser.add_argument("--project-dir", default=".", help="project directory (default: current directory)")
    audit_parser.set_defaults(handler=command_audit)

    tokens_parser = commands.add_parser("tokens", help="work with DeSlop design tokens")
    token_commands = tokens_parser.add_subparsers(dest="tokens_command", required=True)
    generate_parser = token_commands.add_parser("generate", help="generate platform token adapters")
    generate_parser.add_argument("--repo", help="path to a DeSlop repository checkout")
    generate_parser.set_defaults(handler=command_tokens_generate)

    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        code = args.handler(args)
    except KeyboardInterrupt:
        code = 130
    raise SystemExit(code)


if __name__ == "__main__":
    main()
