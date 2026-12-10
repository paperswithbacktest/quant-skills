from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class SkillStructureTests(unittest.TestCase):
    def test_metadata(self):
        paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(paths), 6)
        for path in paths:
            with self.subTest(path=path):
                text = path.read_text(encoding="utf-8")
                match = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", text)
                self.assertIsNotNone(match)
                name, description = match.groups()
                self.assertEqual(name, path.parent.name)
                self.assertLessEqual(len(name), 64)
                self.assertLessEqual(len(description), 1024)
                self.assertTrue(text[match.end():].strip())

if __name__ == "__main__":
    unittest.main()
