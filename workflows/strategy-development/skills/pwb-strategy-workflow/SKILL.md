---
name: pwb-strategy-workflow
description: Guide a beginner from a systematic strategy idea through PWB data, implementation, evaluation, a GitHub repository, and paper trading with checkpoint receipts.
---

Open or resume a workflow. Show the current phase, its goal and one next action. Explain an unfamiliar term in a sentence. Ask the smallest question that blocks meaningful progress. When the user has no market or horizon in mind, propose one small liquid paper example and state what would falsify it.

| Phase | Produce before moving on |
| --- | --- |
| Idea | A falsifiable rule, benchmark, evaluation window and success/rejection threshold |
| Data | The smallest suitable sample, revision IDs, actual availability times and rights |
| Strategy | Signal and execution code, one explicit sizing rule, a smoke test with real runner receipts |
| Evaluation | Chronological test, costs and financing, net results, limits and a decision to keep, revise or stop |
| Repository | README, dependency lock, strategy, tests, sample configuration, reproduction receipt and reviewed diff |
| Paper | An explicit simulated account, confirmed instrument mappings, order/fill/position reconciliation and retry safeguards |
| Monitoring | A heartbeat, loss and reconciliation alerts, a tested halt and a manual recovery path |

If the timing, funding or smoke evidence fails, mark performance unvalidated and ask for the smallest fill or test artifact that would resolve it. Pause repository handoff and paper onboarding until the replay passes. When a proposed data substitute measures something else, state the difference before offering a separate experiment.

Load the technical skill for a specific operation only when that step needs it. Store paths and hashes of evidence in the workflow. A recorded artifact is a pointer for review. After a substantive change, reopen the earliest affected phase and rebuild its dependent receipts. Pause and reconcile whenever connectivity, account identity or the broker book is uncertain. This workflow ends with evidence from mock or paper trading and leaves live authorization to a separate process.
