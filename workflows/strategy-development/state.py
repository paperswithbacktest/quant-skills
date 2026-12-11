"""Small local evidence ledger for a strategy-development workflow."""
from contextlib import contextmanager
import json
from pathlib import PurePosixPath
import re
import sqlite3

STAGES = {
    "idea": (("hypothesis", "metric"), "Write a falsifiable idea and freeze the tradable benchmark and net risk-return criteria."),
    "data": (("availability", "rights"), "Pin one usable data sample, its availability and rights."),
    "strategy": (("rule", "smoke"), "Implement the rule and save an executable smoke-test receipt."),
    "validation": (("fees", "holdout"), "Save the chronological holdout versus the benchmark, including net Sharpe, drawdown, Calmar and cost stress."),
    "repo": (("commit", "run_receipt"), "Prepare a reviewed commit and a reproduction receipt."),
    "paper": (("paper_identity", "reconciled"), "Confirm the simulated account and reconcile orders, fills and positions."),
    "monitor": (("alerts", "halt_test"), "Test operational alerts, halt and manual recovery."),
}

def _identifier(value):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,63}", value):
        raise ValueError("Use a short identifier made of letters, numbers, dots, underscores or hyphens.")
    return value


def _evidence(artifact, sha256):
    path = PurePosixPath(artifact)
    if (path.is_absolute() or "\\" in artifact or not artifact or
        any(part in {"", ".", ".."} for part in artifact.split("/"))):
        raise ValueError("Use a repository-relative artifact path.")
    if not re.fullmatch(r"[0-9a-f]{64}", sha256):
        raise ValueError("Provide the lowercase SHA-256 of the artifact.")
    return {"artifact": str(path), "sha256": sha256}


class Workflow:
    def __init__(self, path):
        self.path = path
        with self._connection() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS workflow (
                    id TEXT PRIMARY KEY, goal TEXT NOT NULL, revision INTEGER NOT NULL,
                    evidence TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS event (
                    workflow_id TEXT NOT NULL, id TEXT NOT NULL, payload TEXT NOT NULL,
                    revision INTEGER NOT NULL, PRIMARY KEY (workflow_id, id)
                );
            """)

    @contextmanager
    def _connection(self, write=False):
        db = sqlite3.connect(self.path, timeout=5)
        db.row_factory = sqlite3.Row
        try:
            if write:
                db.execute("BEGIN IMMEDIATE")
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    @staticmethod
    def _load(db, workflow_id):
        row = db.execute("SELECT * FROM workflow WHERE id = ?", (workflow_id,)).fetchone()
        if row is None:
            raise ValueError("Unknown workflow.")
        return dict(row, evidence=json.loads(row["evidence"]))

    @staticmethod
    def _status(state):
        for stage, (required, action) in STAGES.items():
            missing = [key for key in required if key not in state["evidence"]]
            if missing:
                return {**state, "stage": stage, "missing": missing, "next_action": action,
                        "can_submit_live": False}
        return {**state, "stage": "complete", "missing": [],
                "next_action": "Review the paper receipts and continue simulated monitoring.",
                "can_submit_live": False}

    def start(self, workflow_id, goal):
        _identifier(workflow_id)
        goal = goal.strip()
        if not goal or len(goal) > 400:
            raise ValueError("Give a goal of 1–400 characters.")
        with self._connection(write=True) as db:
            db.execute("INSERT OR IGNORE INTO workflow VALUES (?, ?, 0, '{}')", (workflow_id, goal))
            state = self._load(db, workflow_id)
            if state["goal"] != goal:
                raise ValueError("This workflow ID already has a different goal.")
            return self._status(state)

    def status(self, workflow_id):
        _identifier(workflow_id)
        with self._connection() as db:
            return self._status(self._load(db, workflow_id))

    def record(self, workflow_id, event_id, revision, key, artifact, sha256):
        payload = {"operation": "record", "key": key, **_evidence(artifact, sha256)}
        return self._update(workflow_id, event_id, revision, payload)

    def revise(self, workflow_id, event_id, revision, stage, reason):
        if stage not in STAGES or not reason.strip() or len(reason) > 400:
            raise ValueError("Provide an existing phase and a concise reason.")
        payload = {"operation": "revise", "stage": stage, "reason": reason.strip()}
        return self._update(workflow_id, event_id, revision, payload)

    def _update(self, workflow_id, event_id, revision, payload):
        _identifier(workflow_id)
        _identifier(event_id)
        raw = json.dumps(payload, sort_keys=True)
        with self._connection(write=True) as db:
            state = self._load(db, workflow_id)
            event = db.execute("SELECT payload FROM event WHERE workflow_id = ? AND id = ?",
                               (workflow_id, event_id)).fetchone()
            if event:
                if raw != event["payload"]:
                    raise ValueError("Event ID already used for a different operation.")
                return self._status(state)
            if revision != state["revision"]:
                raise ValueError("Stale revision. Read workflow_status before retrying.")
            if payload["operation"] == "record":
                key = payload["key"]
                if key not in self._status(state)["missing"]:
                    raise ValueError("Evidence key is outside the current checkpoint. Reopen it to revise evidence.")
                state["evidence"][key] = {k: payload[k] for k in ("artifact", "sha256")}
            else:
                phases = list(STAGES)
                for phase in phases[phases.index(payload["stage"]):]:
                    for key in STAGES[phase][0]:
                        state["evidence"].pop(key, None)
            state["revision"] += 1
            db.execute("UPDATE workflow SET revision = ?, evidence = ? WHERE id = ?",
                       (state["revision"], json.dumps(state["evidence"]), workflow_id))
            db.execute("INSERT INTO event VALUES (?, ?, ?, ?)",
                       (workflow_id, event_id, raw, state["revision"]))
            return self._status(state)
