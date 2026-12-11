import hashlib
import unittest
from scripts.build_bundle import build_bundle


class BundleTest(unittest.TestCase):
    def test_deterministic_and_complete(self):
        bundle = build_bundle()
        self.assertEqual(bundle, build_bundle())
        names = [entry["name"] for entry in bundle["skills"]]
        self.assertEqual(names, sorted(set(names)))
        self.assertEqual(names, ["pwb-backtest", "pwb-find-ideas", "pwb-improve",
                                 "pwb-stress-test"])
        for entry in bundle["skills"]:
            self.assertEqual(entry["sha256"],
                             hashlib.sha256(entry["content"].encode()).hexdigest())
