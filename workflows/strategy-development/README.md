# Strategy development workflow

This is an opt-in workflow for people building a systematic strategy. The
workflow skill explains the steps and asks one useful question at a time.
The local MCP server stores the current phase and evidence pointers for each
named strategy. It can resume after the chat or server restarts.

| Phase | Checkpoint |
| --- | --- |
| Idea | A falsifiable rule, benchmark and rejection criterion |
| Data | A dated sample, revisions, availability and usage rights |
| Strategy | Signal and execution code plus an executable smoke test |
| Validation | A chronological holdout and a same-book net result with costs |
| Repository | A reviewed GitHub diff and a reproducibility receipt |
| Paper | An explicit simulated account and reconciled orders, fills and positions |
| Monitoring | Alerts, a tested stop and a manual recovery path |

The optional `pwb-find-better-strategy` skill owns the investment decision from a falsifiable idea through a frozen, cost-aware holdout. It can run independently of the beginner guide and state ledger. Install the technical skills from `profiles/codex-minimal/skills/` alongside it when evaluating real PWB data, producing Tradewind execution evidence or preparing an authorized paper proposal.

Load a technical skill when that phase needs it. For example, use the short
Tradewind replay guide for a funded smoke test and the research API guide for
a CPCV/PBO receipt. A failed look-ahead, funding or smoke check sends the user
back to the earliest affected checkpoint.

## Run locally

From the repository root, copy the workflow skill to the project's local
skills and register the server with an absolute interpreter, source and
database path. The default Quant Skills bundle is independent of this
installation.

```sh
python3 -m venv .venv-workflow
.venv-workflow/bin/python -m pip install 'mcp==1.30.0'
mkdir -p .agents/skills
cp -R workflows/strategy-development/skills/. .agents/skills/
codex mcp add pwb-strategy-workflow -- \
  /absolute/project/.venv-workflow/bin/python \
  /absolute/project/workflows/strategy-development/server.py \
  --db /absolute/project/.pwb-workflow.sqlite
```

- `workflow_start` opens a named goal and returns the first missing evidence.
- `workflow_status` resumes using the same workflow ID and shows one next action.
- `workflow_record` records a repo-relative artifact, its SHA-256, the current
  revision and an event ID. The event ID makes a retry idempotent.
- `workflow_revise` reopens a changed phase and its dependents. Prior events
  remain in the local database.

The offline research adapter can call `compare_after_smoke` from `research_batch.py`. It runs a smoke for each declared candidate using the existing replay callback, checks the execution, look-ahead, costs and funding receipts, and passes only eligible candidates to the existing comparison callback. The result retains blocked candidates and their smoke evidence.

Evidence is recorded for review. The ledger validates the shape and order of
evidence pointers. A reviewer still checks their contents. Keep the database,
qualified datasets, broker state and credentials out of Git. A compact
strategy repo can contain `strategy.py`, tests, a dependency lock, a sample
configuration and a README with the reproduce command. Review the staged
paths before opening a PR.

## Paper broker handoff

The workflow ends at simulated monitoring. Start with a Tradewind simulator
proposal and inspect the planned orders. For a separate, authorized IBKR paper
connection, confirm the expected paper account from the broker session, qualify
the contracts and reconcile orders, executions and positions before any send
or retry. The MCP tools run locally and record checkpoint evidence.

[IBKR paper-account limitations](https://ibkrcampus.com/campus/glossary-terms/paper-trading-account/) ·
[IBKR execution fields](https://ibkrcampus.com/docs/tws-api/ref/execution)

Run the workflow checks from this directory:

```sh
/absolute/project/.venv-workflow/bin/python -m unittest -q test_workflow.py test_research_batch.py
/absolute/project/.venv-workflow/bin/python smoke_mcp.py
```

The stdio smoke uses a temporary SQLite database and tests resume after the
server restarts. It uses no broker connection.
