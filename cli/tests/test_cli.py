import json
import tempfile
import unittest
from pathlib import Path

from deslop_cli.cli import command_audit, command_init, detect_sources, load_config


class CliTests(unittest.TestCase):
    def test_init_creates_config_and_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            args = type("Args", (), {"project_dir": temp, "authority": "material-3", "force": False})()
            self.assertEqual(command_init(args), 0)
            path = Path(temp) / ".deslop" / "config.json"
            original = path.read_text(encoding="utf-8")
            self.assertEqual(json.loads(original)["primary_authority"], "material-3")
            self.assertEqual(command_init(args), 1)
            self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_detects_multiple_system_markers(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "app.css").write_text(
                ":root { --md-sys-color-primary: red; --fluent-brand-foreground: blue; }",
                encoding="utf-8",
            )
            found = detect_sources(root)
            self.assertIn("material-3", found)
            self.assertIn("fluent-2", found)

    def test_audit_reports_unapproved_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            config_dir = root / ".deslop"
            config_dir.mkdir()
            (config_dir / "config.json").write_text(
                json.dumps({"version": 1, "primary_authority": "material-3", "allowed_sources": []}),
                encoding="utf-8",
            )
            (root / "styles.css").write_text("--md-sys-color-primary: red; --cds-text-primary: black;", encoding="utf-8")
            args = type("Args", (), {"project_dir": temp})()
            self.assertEqual(command_audit(args), 1)

    def test_allowed_source_is_not_a_conflict(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            config_dir = root / ".deslop"
            config_dir.mkdir()
            (config_dir / "config.json").write_text(
                json.dumps({"version": 1, "primary_authority": "material-3", "allowed_sources": ["carbon"]}),
                encoding="utf-8",
            )
            (root / "styles.css").write_text("--md-sys-color-primary: red; --cds-text-primary: black;", encoding="utf-8")
            args = type("Args", (), {"project_dir": temp})()
            self.assertEqual(command_audit(args), 0)

    def test_audit_requires_authority_when_it_finds_one_system(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            config_dir = root / ".deslop"
            config_dir.mkdir()
            (config_dir / "config.json").write_text(
                json.dumps({"version": 1, "primary_authority": None, "allowed_sources": []}),
                encoding="utf-8",
            )
            (root / "styles.css").write_text("--md-sys-color-primary: red;", encoding="utf-8")
            args = type("Args", (), {"project_dir": temp})()
            self.assertEqual(command_audit(args), 1)

    def test_scanner_skips_dependency_directories(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            dependency = root / "node_modules" / "example"
            dependency.mkdir(parents=True)
            (dependency / "vendor.css").write_text("--cds-text-primary: black;", encoding="utf-8")
            self.assertEqual(detect_sources(root), {})

    def test_missing_config_is_an_error(self):
        with tempfile.TemporaryDirectory() as temp:
            _, error = load_config(Path(temp))
            self.assertIn("deslop init", error)


if __name__ == "__main__":
    unittest.main()
