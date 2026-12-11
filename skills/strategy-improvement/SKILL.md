---
name: strategy-improvement
description: Improve a verified trading strategy with controlled variations and a preserved holdout.
---

# Improve a strategy against a frozen baseline

Fix the measurement before changing the strategy. Save the baseline commit, input hashes,
executable calendar, engine, costs, initial cash and annualization. Predeclare a mechanism,
one change axis, small candidate grid, primary paired metric, minimum effect, adverse-cost
and delay scenarios, rejection threshold, trial budget and final chronological holdout.

Run baseline and variants on identical time and data rights. Preserve cash days, shared
burn-in and failed trials. A failure is an outcome with a reason; a variant missing required
dates has no paired estimate until the missingness is resolved. For the main comparison use
aligned per-period net returns and report the change in exposure, turnover, financing and
capacity. If exposure changed, add a fair risk- or exposure-matched baseline using a scaling
rule fixed in training. Separate improvements in implementation from improvements in the
signal.

Estimate uncertainty with contiguous aligned blocks of strategy and baseline observations.
Inspect neighboring parameters, cost and execution delays, and the concentration of effect
by date or instrument. Record all tried variants, including informal trials once they
affected decisions. Use `overfitting-detection` when selecting among many candidates. A
single grid winner near the edge of a search range is a reason to challenge the mechanism in
development.

Select one candidate and freeze it with the acceptance rule before using the holdout once.
Require the paired effect, predeclared uncertainty rule and execution constraints to hold
together. Return the run table, a paired effect and uncertainty estimate, a cost/exposure
bridge, the holdout verdict and reproducibility details. If the result fails, preserve the
holdout result and consider a new hypothesis with fresh evaluation data.
