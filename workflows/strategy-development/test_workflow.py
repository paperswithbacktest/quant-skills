from pathlib import Path
import tempfile
import unittest

from state import STAGES, Workflow


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "workflow.sqlite"
        self.workflow = Workflow(self.path)
        self.state = self.workflow.start("sample", "Test a monthly ETF rule in paper mode")

    def record(self, key, revision, event=None):
        return self.workflow.record("sample", event or key, revision, key, f"evidence/{key}.json", "a" * 64)

    def test_checkpoint_resume_and_revisions(self):
        self.assertEqual(self.state["stage"], "idea")
        with self.assertRaisesRegex(ValueError, "outside"):
            self.record("fees", 0)
        s = self.record("hypothesis", 0)
        self.assertEqual(self.record("hypothesis", 0), s)
        with self.assertRaisesRegex(ValueError, "already used"):
            self.record("metric", 1, event="hypothesis")
        with self.assertRaisesRegex(ValueError, "Stale"):
            self.record("metric", 0)
        self.assertEqual(self.record("metric", 1)["stage"], "data")
        s = self.record("availability", 2)
        s = self.record("rights", s["revision"])
        self.assertEqual(Workflow(self.path).status("sample"), s)
        s = self.workflow.revise("sample", "new-vintage", s["revision"], "data", "Availability revised")
        self.assertEqual(s["stage"], "data")
        self.assertEqual(set(s["evidence"]), {"hypothesis", "metric"})

    def test_full_workflow_has_no_live_authority(self):
        s = self.state
        for keys, _ in STAGES.values():
            for key in keys:
                s = self.record(key, s["revision"])
                self.assertFalse(s["can_submit_live"])
        self.assertEqual(s["stage"], "complete")
        s = self.workflow.revise("sample", "account-mismatch", s["revision"], "paper", "Mock account mismatch")
        self.assertEqual(s["stage"], "paper")
        self.assertNotIn("alerts", s["evidence"])
        self.assertIn("run_receipt", s["evidence"])

    def test_evidence_pointer_validation(self):
        for path, digest in (("../sample", "a" * 64), ("/tmp/mismatch", "a" * 64), ("proof", "invalid")):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.workflow.record("sample", "record", 0, "hypothesis", path, digest)
        self.assertEqual(self.workflow.status("sample")["revision"], 0)


if __name__ == "__main__":
    unittest.main()
