---
name: strategy-falsification
description: Design and run predeclared tests that could disprove a systematic trading hypothesis, including costs, robustness and independent validation.
---

# Falsify before accepting

Write a falsifiable economic hypothesis, intended deployment universe and horizon. Choose the primary metric, minimum effect, failure criteria and experiment budget before running tests.

- Include simple baselines and negative controls; justify a null model consistent with the data's dependence structure.
- Test realistic fee, slippage and borrow-cost scenarios, execution delays and liquidity constraints.
- Test nearby parameters, subperiods and markets where the mechanism should apply. Do not search indefinitely for a passing subgroup.
- Use chronological out-of-sample evaluation; purge overlapping labels where applicable; reserve a final untouched holdout. A failed holdout is not a new tuning set.
- Record every variant, failed run, seed, version and evaluation window. Use PWB experiment endpoints only when documented, permitted and explicitly desired; otherwise maintain a local journal.
- Evaluate uncertainty, multiple testing and stability. A positive Sharpe alone is not evidence of a robust edge.

Return the predeclared falsifiers, observed results, deviations from plan, and a verdict: rejected, inconclusive, or provisionally supported. Explain what would change the verdict. Never promise future returns.
