---
name: regime-analysis
description: Test strategy behavior across predeclared economic and market regimes without selecting retrospectively favorable windows.
---

# Diagnose where a strategy makes and loses money

Decide whether regimes describe realized history or are features for future decisions. For
an actionable regime, freeze the inputs, thresholds or estimator, and update cadence on
training data. Use trailing observables available at decision time. If using a latent-state
model, use one-sided filtering for decisions. Smoothed states use later data. Apply the
actual execution lag to positions associated with a decision.

1. Choose a clock for attribution before looking at results. Attribute a holding-period
   return to the regime known when exposure was established, or label it with the regime at
   the start of the return interval for a contemporaneous risk analysis. Record which
   question the clock answers. Keep actual cash balances, fees and open positions from the
   continuous run.
2. Put the strategy and baseline on the same calendar. Per regime, report observation count,
   number and distribution of contiguous episodes, exposure, turnover, gross/net
   contribution and paired excess return. Use additive log contributions for a strategy with
   positive equity when reconciling compounded returns. If a tail result is dominated by one
   episode, show the estimate with and without that episode.
3. Assess uncertainty in chronological blocks or episodes. Resample strategy and baseline
   together and repeat the regime aggregation. Isolated observations selected from the same
   state are dependent. Report sensitivity to block size and state definitions frozen on
   training data. When computing portfolio drawdown, use the actual chronological NAV. A
   curve built by stitching disconnected observations from one state is a conditional
   statistic and does not measure a continuously experienced drawdown.
4. Run prefix and persistence checks. A later volatility spike should leave earlier states
   invariant. Compare with simple predeclared partitions such as training-calibrated
   trailing volatility and a baseline with similar exposure. Show all regimes, including
   those with too few episodes for a stable estimate. A post-hoc partition can guide future
   research without supporting a prospective claim.

Return the regime definition and availability clock, a dated exposure trace around
transitions, a coverage and attribution table, and the states where the effect is too
fragile to support a decision.
