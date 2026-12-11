"""pwb-stress-test example: the numeric tests behind a verdict.

Inputs are daily series already produced by a backtest (for instance the
``same_book`` rows of ``backtest_same_book.py``): nothing here re-runs the
strategy, so a look-ahead or universe defect must be found in the code first.
"""
import math

import numpy as np
import pandas as pd
from pwb.research_overfitting import probability_of_backtest_overfitting
from pwb.research_statistics import deflated_sharpe_ratio, estimate_sharpe


def annual_sharpe(returns, periods=252):
    r = np.asarray(returns, dtype=float)
    return float(r.mean() / r.std(ddof=1) * math.sqrt(periods))


def sharpe_with_error(returns, periods=252):
    """Annualised Sharpe and its standard error, about 1/sqrt(years)."""
    years = len(returns) / periods
    return {"sharpe": annual_sharpe(returns, periods), "se": 1 / math.sqrt(years),
            "years": years}


def subperiods(returns: pd.Series, n=3, periods=252):
    """Sharpe in n contiguous, equal sub-periods: an edge should not live in one."""
    return [{"start": str(c.index[0].date()), "end": str(c.index[-1].date()),
             "sharpe": annual_sharpe(c, periods)}
            for c in np.array_split(returns, n)]


def cost_stress(marks: pd.DataFrame, multiple):
    """Net NAV if every fee of the SAME book cost ``multiple`` times more.

    First order: the fills stay those of the run. ``marks`` has columns
    ``net`` and ``fees`` (cumulative), indexed by date.
    """
    return marks["net"] - (multiple - 1) * marks["fees"]


def deflated(selected_returns, candidate_returns: pd.DataFrame, trials):
    """Probability that the selected Sharpe beats the best of ``trials`` lucky ones.

    ``trials`` counts every variant tried, including the ones discarded;
    the Sharpe dispersion is read from the candidates actually kept.
    """
    per_period = [estimate_sharpe(candidate_returns[c].to_numpy()).sharpe
                  for c in candidate_returns]
    return deflated_sharpe_ratio(estimate_sharpe(np.asarray(selected_returns)),
                                 float(np.std(per_period, ddof=1)), int(trials))


def pbo(candidate_returns: pd.DataFrame, n_blocks=8):
    """Probability of backtest overfitting over aligned candidate returns."""
    matrix = candidate_returns.dropna().to_numpy()
    matrix = matrix[len(matrix) % n_blocks:]  # drop the oldest rows to fit the blocks
    return probability_of_backtest_overfitting(matrix, n_blocks=n_blocks).pbo


def placebo_pvalue(returns: pd.Series, signal: pd.Series, draws=500, block=21, seed=0):
    """Share of block-shuffled signals that earn at least the real one.

    ``returns`` is the asset return realised AFTER each signal date; shifting
    whole blocks keeps the signal's autocorrelation and turnover.
    """
    rng = np.random.default_rng(seed)
    r, s = returns.to_numpy(), signal.to_numpy()
    real = float(np.mean(r * s))
    blocks = [s[i:i + block] for i in range(0, len(s), block)]
    hits = 0
    for _ in range(draws):
        order = rng.permutation(len(blocks))
        fake = np.concatenate([blocks[i] for i in order])[: len(r)]
        hits += float(np.mean(r * fake)) >= real
    return (hits + 1) / (draws + 1)
