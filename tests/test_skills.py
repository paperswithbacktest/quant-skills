from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]

class SkillStructureTests(unittest.TestCase):
    def test_metadata(self):
        paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual([p.parent.name for p in paths],
                         ["pwb-backtest", "pwb-find-ideas", "pwb-improve", "pwb-stress-test"])
        for path in paths:
            with self.subTest(path=path):
                text = path.read_text(encoding="utf-8")
                match = re.match(r"\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", text)
                self.assertIsNotNone(match)
                name, description = match.groups()
                self.assertEqual(name, path.parent.name)
                self.assertLessEqual(len(name), 64)
                self.assertLessEqual(len(description), 1024)
                body = text[match.end():]
                self.assertTrue(body.strip())
                self.assertLessEqual(len(text.split()), 600)
                self.assertTrue(description.startswith("Use when"))
                for link in re.findall(r"blob/main/(examples/[\w./]+)", body):
                    self.assertTrue((ROOT / link).is_file(), link)

REMOVED_IN_0_3_0 = (
    "activity-bars", "afml-research-workflow", "alpha-discovery", "backtest-audit",
    "common-pitfalls", "entropy-features", "event-labeling", "feature-dependence",
    "feature-importance", "financial-ml-validation", "fractional-differentiation",
    "market-data-selection", "market-microstructure", "nested-model-selection",
    "overfitting-detection", "paper-to-strategy", "portfolio-construction",
    "probability-bet-sizing", "pwb-getting-started", "quant-autoresearch",
    "regime-analysis", "sequential-bootstrap", "sequential-ensemble",
    "strategy-falsification", "strategy-improvement", "strategy-replication",
    "structural-breaks", "transaction-cost-modeling",
)


class NoStaleReferencesTest(unittest.TestCase):
    def test_removed_skills_are_not_referenced(self):
        pattern = re.compile(r"(?<![\w-])(%s)(?![\w-])" % "|".join(REMOVED_IN_0_3_0))
        skip = {"CHANGELOG.md", "tests/test_skills.py"}
        for path in ROOT.rglob("*"):
            rel = path.relative_to(ROOT).as_posix()
            if (not path.is_file() or rel in skip or rel.startswith((".git/", "dist/"))
                    or "__pycache__" in rel or path.suffix in {".png", ".zip"}):
                continue
            with self.subTest(path=rel):
                self.assertIsNone(pattern.search(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
