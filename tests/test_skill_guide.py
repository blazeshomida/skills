"""Keep the skill-picker guide in step with the collection."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
GUIDE = SKILLS / "skill-picker" / "references" / "guide.md"


class SkillGuideTests(unittest.TestCase):
    def test_guide_lists_exactly_the_collection(self) -> None:
        skills = {path.name for path in SKILLS.iterdir() if path.is_dir()}
        text = GUIDE.read_text(encoding="utf-8")
        listed = set(re.findall(r"^- `([a-z0-9-]+)`:", text, re.MULTILINE))
        listed |= set(re.findall(r"^- `([a-z0-9-]+)` \(user-invoked\):", text, re.MULTILINE))
        self.assertEqual(sorted(skills - listed), [], "skills missing from the guide")
        self.assertEqual(sorted(listed - skills), [], "guide lists unknown skills")


if __name__ == "__main__":
    unittest.main()
