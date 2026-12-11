---
name: quant-autoresearch
description: Orchestrate bounded, reproducible research loops for systematic trading hypotheses with local backtests and independent validation.
---

# Research loop

1. Establish scope, available data and explicit experiment/compute budget. Never place live orders.
2. Search papers and strategies through documented PWB tools when available; identify a plausible mechanism and a falsifier. Use paper-to-strategy for replication.
3. Freeze the evaluation plan and final holdout. Record planned variants, baselines, costs and stopping conditions before running.
4. Implement using pwb-getting-started; run backtest-audit and fix critical issues before interpreting results.
5. Run the predeclared trials with Tradewind; store all attempts, including failures, with reproducible settings. Use a local log by default; only write to a connected account when authorized and supported.
6. Apply strategy-falsification and financial-ml-validation as applicable. Reject or record inconclusive results rather than repeatedly optimizing the holdout.
7. Stop at budget or predefined decision threshold. Produce a research report with evidence, failed hypotheses, limitations and next proposed experiment. Publication and live deployment require separate review.

Do not claim to have executed tests or experiments unless their output is available.

For financial ML, start with `afml-research-workflow`. Freeze a machine-readable experiment specification and reject unaccounted trials; consult current API capabilities before any remote write. Independent evaluation is required even if synthetic unit tests pass.
