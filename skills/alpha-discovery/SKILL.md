---
name: alpha-discovery
description: Develop economically motivated, falsifiable systematic trading hypotheses before running experiments.
---

# Convert a market story into a discriminating experiment

Write a mechanism with who trades, why there is a constraint or slow reaction, the predicted
sign, horizon, affected securities, and the feature actually available before the decision.
Search papers and the PWB catalog for existing versions of the effect. Compare the formation
date, exposure and execution rather than declaring novelty from the strategy name.

For each candidate, specify a simple benchmark, an economic prediction that the benchmark
lacks, and a negative control that should erase the mechanism while preserving nuisance
exposures. For example, for delayed reaction to a release, compare with a
size/liquidity-matched control and shift the release dates within appropriate calendar and
issuer strata. Keep the real data availability and tradability rules in both runs. Avoid iid
shuffles of observations when the effect depends on overlapping outcomes, serial correlation
or common market shocks.

Set a trial budget, economic minimum, direction, time window, target universe and
cost/capacity guardrails before the run. Name two competing explanations and one observable
discriminator for each. If the control behaves like the signal, inspect calendar or risk
exposures before spending more trials on parameter search. Log rejected and inconclusive
hypotheses. Use `quant-autoresearch` for the experiment log and `strategy-falsification` to
decide whether to freeze a candidate for holdout.
