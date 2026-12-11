---
name: pwb-find-better-strategy
description: Research a systematic strategy or portfolio improvement with PWB data, Tradewind and Toolbox. Use for an alpha idea, a stronger combination, or a request to decide whether an existing strategy merits paper trading.
---

Turn the request into one testable investment decision. Record the incumbent, a tradable benchmark, the proposed economic mechanism, and the net performance and risk criteria. Freeze the risk budget, executable time, trial budget, development window and unopened test window.

1. **Find a usable signal.** Check the relevant PWB data revision, universe, and when each input becomes known or tradable. Trace one signal observation to its first permissible fill. If the required input is unavailable, state which claim is blocked and test a substitute only as a different hypothesis.
2. **Propose a small set.** Include a simple comparator and materially different candidates. For a combination, include each stand-alone sleeve and an equal-weight blend under the same sizing and limits. Write the mechanism and falsifier for each. Record every trial including failures.
3. **Run execution evidence first.** Load `pwb-tradewind-replay` for one decision and fill, then for development replays. Inspect the harness and funding checks. Read actual commissions, slippage and borrow if applicable. Compare gross and net on the same book. Reject unverifiable or broken runs before ranking.
4. **Select on development only.** Compare net excess return, Sharpe, maximum drawdown, Calmar, turnover and cost stress. Use `pwb-research-receipts` when ranking several candidates and eligible sample length supports it. Keep the candidate matrix and disclose any diagnostic that is unavailable. Freeze one finalist and the comparator before opening the chronological test.
5. **Decide.** Replay once on the held-out period. Cite the run IDs and compare against criteria individually. Report the mechanism that held or failed. Choose keep for paper, revise on fresh data, or stop. Development-only evidence can justify a finalist for validation. A held-out failure stays in the record. Use `pwb-paper-proposal` only after a passing research review and a request for a simulated proposal.

Before starting, check how many tool turns remain before the candidate must be frozen. Reserve a development comparison after the smoke. If the runner can stop a batch on a failed smoke, queue the smoke and dependent comparison together. Otherwise ask for a further tool turn or reduce the number of candidates. When evidence ends at the smoke, mark the research incomplete and name the comparison needed to resume.

When the finalist clears the incumbent but trails a simple allocation, report which improvement justifies the added complexity.

For every conclusion, cite the PWB dataset revision, strategy or configuration SHA, actual checked run, and cost assumptions. Keep the beginner MCP state ledger optional when the user requests checkpoints or resumability.
