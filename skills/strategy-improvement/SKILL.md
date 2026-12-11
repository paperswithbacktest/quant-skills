---
name: strategy-improvement
description: Improve a verified trading strategy with controlled variations and a preserved holdout.
---

# Improve a strategy

Start from an audited, reproducible baseline. Repair measurement defects first. Predeclare a hypothesis, one changed axis, variants, benchmark, falsifier and budget. Keep costs and universe consistent unless that is the declared axis.
Run local Tradewind backtests for each variant and record all results including failures. Use financial-ml-validation and strategy-falsification as applicable. Never promote a variant solely for higher full-sample Sharpe. Keep the final holdout untouched until the selection is frozen; report incremental effects, sensitivity and limitations.
