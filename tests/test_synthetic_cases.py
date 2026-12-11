import unittest
from decimal import Decimal
import re

from benchmarks.synthetic_cases import cases


class SyntheticCasesTest(unittest.TestCase):
    def test_seed_and_coverage(self):
        a,b=cases(42),cases(42)
        self.assertEqual(a,b)
        self.assertEqual(len(a),12)
        self.assertEqual(len({x["id"] for x in a}),len(a))
        self.assertNotEqual(cases(43),a)
        self.assertIn("valid-trailing",{x["id"] for x in a})
        self.assertTrue(all(x["prompt"] and x["expected"] for x in a))

    def test_fill_ledger_matches_expected_net(self):
        for seed in range(10):
            items = {case["id"]: case for case in cases(seed)}
            case = items["observed-fill-reconciliation"]
            quantity, buy, sell, fee = map(Decimal, re.search(
                r"buys (\d+) shares at ([\d.]+) and later sells them at ([\d.]+)\."
                r".*charges (\d+) bps", case["prompt"]
            ).groups())
            fee_rate = fee / 10_000
            cash = -quantity * buy * (1 + fee_rate) + quantity * sell * (1 - fee_rate)
            self.assertIn(f"net P&L {cash:.6f}", case["expected"][1])
