"""Regression tests for structural validation."""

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


if __name__ == "__main__":
    unittest.main()
