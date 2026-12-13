"""Regression tests for structural validation."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import check_references, validate_collection


class ValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / "example"
        self.skill.mkdir()
        self.entry = self.skill / "SKILL.md"
        self.entry.write_text(
            "---\nname: example\ndescription: Example skill.\n---\n",
            encoding="utf-8",
        )

    def append(self, body: str) -> None:
        with self.entry.open("a", encoding="utf-8") as file:
            file.write(body)

    def test_valid_skill(self) -> None:
        self.assertEqual(validate_collection(self.root), [])

    def test_invalid_metadata(self) -> None:
        self.entry.write_text("---\nname: Other\n---\n", encoding="utf-8")
        self.assertTrue(validate_collection(self.root))

    def test_missing_entrypoint(self) -> None:
        self.entry.unlink()
        self.assertTrue(validate_collection(self.root))

    def test_empty_collection(self) -> None:
        self.assertTrue(validate_collection(self.root / "missing"))

    def test_links_and_images(self) -> None:
        self.append(
            "\n[missing](references/missing.md)\n"
            "![missing](assets/missing.png)\n"
            "[reference][ref]\n\n[ref]: references/other.md\n"
        )
        self.assertEqual(len(check_references(self.skill)), 3)

    def test_code_examples_and_external_urls(self) -> None:
        self.append(
            "\n`[example](missing.md)`\n\n"
            "```md\n[example](missing.md)\n```\n"
            "\n[external](https://example.com)\n[anchor](#section)\n"
        )
        self.assertEqual(check_references(self.skill), [])

    def test_nested_and_encoded_paths(self) -> None:
        references = self.skill / "references"
        references.mkdir()
        (references / "guide.md").write_text(
            "[entry](../SKILL.md)\n[asset](<other file.md>)\n", encoding="utf-8"
        )
        (references / "other file.md").touch()
        self.append("\n[guide](references/guide.md#section)\n")
        self.assertEqual(check_references(self.skill), [])

    def test_escape_even_if_target_exists(self) -> None:
        (self.root / "outside.md").touch()
        self.append("\n[escape](../outside.md)\n")
        self.assertIn("non-portable", check_references(self.skill)[0])

    def test_symlink_resource(self) -> None:
        (self.skill / "alias.md").symlink_to(self.entry)
        self.assertTrue(validate_collection(self.root))

    def test_existing_empty_collection(self) -> None:
        self.entry.unlink()
        self.skill.rmdir()
        self.assertIn("no skills", validate_collection(self.root)[0])

    def test_wrong_case_entrypoint(self) -> None:
        self.entry.rename(self.skill / "skill.md")
        self.assertTrue(validate_collection(self.root))

    def test_dangling_skill_symlink(self) -> None:
        (self.root / "broken").symlink_to(self.root / "missing", target_is_directory=True)
        self.assertTrue(validate_collection(self.root))

    def test_symlink_skill_directory(self) -> None:
        (self.root / "alias").symlink_to(self.skill, target_is_directory=True)
        self.assertTrue(validate_collection(self.root))

    def test_optional_metadata_constraints(self) -> None:
        for field in ("metadata: invalid", "metadata:\n  author:\n    nested: invalid",
                      "compatibility: ", "license:\n  nested: invalid",
                      "allowed-tools:\n  nested: invalid"):
            with self.subTest(field=field):
                self.entry.write_text(
                    "---\nname: example\ndescription: Example.\n" + field + "\n---\n",
                    encoding="utf-8",
                )
                self.assertTrue(validate_collection(self.root))

    def test_valid_optional_metadata(self) -> None:
        self.entry.write_text(
            "---\nname: example\ndescription: Example.\nlicense: MIT\n"
            "compatibility: Python 3.11+\nallowed-tools: Read Bash(git:*)\n"
            "metadata:\n  version: 1\n  author: Example\n---\n",
            encoding="utf-8",
        )
        self.assertEqual(validate_collection(self.root), [])

    def test_skill_scripts_are_not_executed(self) -> None:
        scripts = self.skill / "scripts"
        scripts.mkdir()
        (scripts / "example.py").write_text(
            "raise RuntimeError('skill code must not run')\n", encoding="utf-8"
        )
        self.append("\n[script](scripts/example.py)\n")
        self.assertEqual(validate_collection(self.root), [])

    def test_malformed_yaml(self) -> None:
        self.entry.write_text("---\nname: [invalid\n---\n", encoding="utf-8")
        self.assertTrue(validate_collection(self.root))

    def test_absolute_and_encoded_traversal(self) -> None:
        self.append("\n[absolute](/etc/passwd)\n[escape](%2e%2e/outside.md)\n")
        self.assertEqual(len(check_references(self.skill)), 2)

    def test_invalid_utf8_resource(self) -> None:
        (self.skill / "bad.md").write_bytes(b"\xff")
        self.assertTrue(validate_collection(self.root))

    def test_cli_failure_status(self) -> None:
        script = Path(__file__).resolve().parents[1] / "scripts" / "validate_skills.py"
        result = subprocess.run(
            [sys.executable, str(script), str(self.root)],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.entry.unlink()
        result = subprocess.run(
            [sys.executable, str(script), str(self.root)],
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SKILL.md", result.stderr)


if __name__ == "__main__":
    unittest.main()
