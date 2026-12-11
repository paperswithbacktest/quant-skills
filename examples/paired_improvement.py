"""pwb-improve example: keep the reference unless a variant is distinguishably better.

Both series are daily NET returns of runs with the same dates, universe,
costs and execution; ``trials`` counts every variant tried so far.
"""
import numpy as np
import pandas as pd
from pwb.research_statistics import deflated_sharpe_ratio, estimate_sharpe


def paired_difference(reference: pd.Series, variant: pd.Series):
    """Daily variant minus reference on the dates both runs cover."""
    both = pd.concat({"ref": reference, "var": variant}, axis=1, join="inner").dropna()
    if len(both) < len(reference.dropna()) * 0.95:
        raise ValueError("the runs cover different dates: rerun on one window")
    return both["var"] - both["ref"]


def block_bootstrap_ci(diff: pd.Series, block=21, draws=2000, seed=0, periods=252):
    """95% interval of the annualised mean difference, contiguous blocks resampled."""
    rng = np.random.default_rng(seed)
    x = diff.to_numpy()
    n = len(x)
    starts = np.arange(0, n - block + 1)
    means = []
    for _ in range(draws):
        picks = rng.choice(starts, size=n // block + 1)
        sample = np.concatenate([x[s:s + block] for s in picks])[:n]
        means.append(sample.mean() * periods)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def decide(reference, variant, trials, trial_sharpe_std, dsr_floor=0.95):
    """'adopt variant' only if the paired gain is distinguishable AND survives N.

    ``trial_sharpe_std`` is the dispersion of the variants' Sharpe ratios in
    the units of the returns, daily and NOT annualised (an annual 0.3 is
    0.3 / sqrt(252) = 0.019): ``deflated_sharpe_ratio`` compares it with a
    per-period Sharpe, and an annual figure deflates every variant to 0.
    """
    diff = paired_difference(reference, variant)
    low, high = block_bootstrap_ci(diff)
    dsr = deflated_sharpe_ratio(estimate_sharpe(variant.loc[diff.index].to_numpy()),
                                trial_sharpe_std, int(trials))
    adopt = low > 0 and dsr >= dsr_floor
    return {"days": len(diff), "gain_ci": (low, high), "dsr": dsr, "trials": trials,
            "decision": "adopt variant" if adopt else "keep reference"}
