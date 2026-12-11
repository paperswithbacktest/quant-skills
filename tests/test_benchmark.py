import unittest

from benchmarks.score import METRICS, summarize


class BenchmarkTest(unittest.TestCase):
    def test_paired_results(self):
        baseline = dict(task_id="x", model="m", repeat=0, condition="baseline",
                        scores={k: 1 for k in METRICS}, critical_failure=False,
                        seconds=10, tokens=50)
        candidate = {**baseline, "condition": "skills", "scores": {k: 2 for k in METRICS}}
        result = summarize([baseline, candidate], ["baseline", "skills"], "baseline")
        self.assertEqual(result["m"]["skills"]["paired_delta_vs_baseline"], .5)
        candidate["critical_failure"] = True
        result = summarize([baseline, candidate], ["baseline", "skills"], "baseline")
        self.assertEqual(result["m"]["skills"]["mean_score"], 0)
        with self.assertRaises(ValueError):
            summarize([baseline], ["baseline", "skills"], "baseline")
        with self.assertRaises(ValueError):
            summarize([baseline, baseline], ["baseline", "skills"], "baseline")

    def test_plan_rejects_an_entire_missing_pair(self):
        baseline = dict(task_id="x", model="m", repeat=0, condition="baseline",
                        scores={k: 2 for k in METRICS}, critical_failure=False,
                        seconds=10, tokens=50)
        conditions = ["baseline", "skills"]
        rows = [baseline, {**baseline, "condition": "skills"}]
        plan = dict(models=["m"], tasks=["x", "y"], conditions=conditions, repeats=1)
        with self.assertRaisesRegex(ValueError, "missing whole pairs"):
            summarize(rows, conditions, "baseline", plan=plan)
        rows += [{**row, "task_id": "y"} for row in rows]
        result = summarize(rows, conditions, "baseline", plan=plan)
        self.assertEqual(result["m"]["skills"]["full_pass_rate"], 1)
        self.assertEqual(result["m"]["skills"]["mean_rubric_scores"]["fidelity"], 2)
