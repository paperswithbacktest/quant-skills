---
name: portfolio-construction
description: Build long-only hierarchical risk parity allocations using PWB Toolbox and test portfolio execution with Tradewind.
---

# Portfolio construction

Reference: López de Prado, AFML chapter 16. Use aligned, point-in-time return series for eligible assets or strategies. Establish benchmark, constraints, rebalance schedule, risk budget and transaction costs first.

```python
from pwb.research_allocation import hierarchical_risk_parity
weights = hierarchical_risk_parity(covariance)
```

Check installed API. Estimate covariance on past data only, map positional weights back to the exact asset order. This implementation uses single-linkage clustering and recursive bisection; weights are nonnegative and sum to one. It does not impose caps, leverage, trading constraints or turnover. Check matrix validity and sensitivity to clustering ties, window length and covariance estimates.
Run continuous portfolio execution in Tradewind with realistic costs, compare equal weight and inverse variance baselines, report concentration, drawdowns and stress periods. Evaluate portfolio performance on a separate holdout.

## Clustered alternatives

With the appropriate installed Toolbox version, `pwb.research_cluster_allocation.nested_minimum_variance(covariance, n_clusters=k)` implements a covariance-only two-level long-only NCO-style allocator. `herc_volatility(covariance, n_clusters=k)` implements a fixed-cut volatility HERC-style allocator. Both return weights, cluster IDs and cluster weights. Choose k only in development data. These are explicit variants, not full automatic HERC/NCO or guaranteed equal marginal risk contributions. Compare the full strategy including rebalances, execution costs and covariance/cluster sensitivity. Never optimize cluster count on final evaluation.
