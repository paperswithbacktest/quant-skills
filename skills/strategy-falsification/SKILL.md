---
name: strategy-falsification
description: Design and run predeclared tests that could disprove a systematic trading hypothesis, including costs, robustness and independent validation.
---

# Falsify before accepting

Write a falsifiable economic hypothesis, intended deployment universe and horizon. Choose
the primary metric, minimum effect, failure criteria and experiment budget before running
tests.

- Include simple baselines and negative controls; justify a null model consistent with the
  data's dependence structure.
- Match each control to a claim. A placebo event should lose access to the actual treatment
  while preserving issuer eligibility, calendar effects and delayed data availability. For
  panel inference, resample entire dated cross-sections in contiguous blocks, keeping both
  strategies and the benchmark aligned. If a null test follows model or parameter selection,
  rerun the same selection in each null draw. Showing only the selected variant against the
  null for a fixed variant understates selection.
- Test realistic fee, slippage and borrow-cost scenarios, execution delays and liquidity
  constraints.
- Test nearby parameters, subperiods and markets where the mechanism should apply. Do not
  search indefinitely for a passing subgroup.
- Use chronological out-of-sample evaluation; purge overlapping labels where applicable;
  reserve a final untouched holdout. A failed holdout is not a new tuning set.
- Record every variant, failed run, seed, version and evaluation window. Use PWB experiment
  endpoints only when documented, permitted and explicitly desired; otherwise maintain a
  local journal.
- Evaluate uncertainty, multiple testing and stability. A positive Sharpe alone is not
  evidence of a robust edge.
- Classify each test as failed, passed or uninformative. A placebo as strong as the real
  signal weakens mechanism attribution. A stress test with too few episodes or missing
  borrow data leaves the relevant claim unresolved. Record these distinctions before making
  a final decision.

Return the predeclared falsifiers, observed results, deviations from plan, and a verdict:
rejected, inconclusive, or provisionally supported. Explain what would change the verdict.
Never promise future returns.
