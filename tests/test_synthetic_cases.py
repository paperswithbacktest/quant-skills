import unittest

from benchmarks.synthetic_cases import cases


class SyntheticCasesTest(unittest.TestCase):
    def test_seed_and_coverage(self):
        a,b=cases(42),cases(42)
        self.assertEqual(a,b)
        self.assertEqual(len(a),8)
        self.assertEqual(len({x["id"] for x in a}),8)
        self.assertNotEqual(cases(43),a)
        self.assertIn("valid-trailing",{x["id"] for x in a})
        self.assertTrue(all(x["prompt"] and x["expected"] for x in a))
