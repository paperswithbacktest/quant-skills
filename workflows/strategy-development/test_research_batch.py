"""Check that a failed smoke cannot silently enter the development comparison."""
import unittest

from research_batch import compare_after_smoke


class ResearchBatchTest(unittest.TestCase):
    def test_only_eligible_candidates_are_compared(self):
        calls = []

        def smoke(candidate):
            calls.append(candidate["id"])
            return {
                "checks": dict(lookahead="pass", execution="pass", costs="pass"),
                "margin": 1 if candidate["id"] == "margin" else 0,
                "orders": 0,
                "traded_value": 0 if candidate["id"] == "inactive" else 100,
            }

        def compare(candidates):
            calls.append("compare")
            return [candidate["id"] for candidate in candidates]

        result = compare_after_smoke(
            [{"id": name} for name in ("ok", "margin", "inactive")], smoke, compare
        )
        self.assertEqual(calls, ["ok", "margin", "inactive", "compare"])
        self.assertEqual(result["comparison"], ["ok"])
        self.assertEqual(result["blocked"], ["margin", "inactive"])

    def test_no_comparison_when_all_smokes_fail(self):
        failed = dict(checks={}, margin=0, orders=0, traded_value=100)
        result = compare_after_smoke(
            [{"id": "missing_checks"}], lambda _: failed,
            lambda _: self.fail("The comparison must not run"),
        )
        self.assertIsNone(result["comparison"])
        self.assertEqual(result["blocked"], ["missing_checks"])
