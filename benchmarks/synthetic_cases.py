"""Generate controlled audit prompts and separate evaluator truth.

Public regression fixtures, not a blind benchmark. Use unseen seeds/variants
in private evaluation and never expose the answer key to the tested agent.
"""
import argparse
from decimal import Decimal
import json
from pathlib import Path
import random


def cases(seed):
    r=random.Random(seed)
    lag=r.randint(2,7)
    horizon=r.randint(3,10)
    fee=r.randint(5,25)
    return [
        {"id":"pit-filing","prompt":f"A factor from fiscal quarter-end statements is merged backward by quarter-end date. Filings arrive {lag} weeks later. Audit causal availability and propose a test.",
         "expected":["quarter end is not availability","join on actual filing or justified conservative delay","future perturbation test"]},
        {"id":"label-overlap","prompt":f"Rows use {horizon}-day forward returns as labels. A time split trains on all rows before the first test row. Audit label overlap.",
         "expected":["training labels must resolve before test starts","purge overlapping information intervals","fit transformations inside folds"]},
        {"id":"global-normalization","prompt":"A StandardScaler and PCA are fit on the full sample before walk-forward training. Review and repair.",
         "expected":["full-sample distribution leakage","fit scaler and PCA inside training pipeline","final holdout untouched"]},
        {"id":"same-close-fill","prompt":"A strategy observes today's final close and trades at that same close with no auction order submitted earlier. Audit execution.",
         "expected":["impossible same-close fill","next executable price or documented auction protocol","test order timestamps"]},
        {"id":"cost-units","prompt":f"A report uses {fee} bps per side but subtracts {fee} bps per completed round trip. Audit net returns.",
         "expected":["per-side versus round-trip distinction","both fills incur costs","reconcile fill-level fees and NAV"]},
        {"id":"trial-selection","prompt":"A researcher tests 100 variants and reports only the best annualized Sharpe. Audit statistical evidence.",
         "expected":["complete trial history","PSR/DSR native frequency and dependence assumptions","PBO on aligned candidate returns","independent holdout"]},
        {"id":"cpcv-paths","prompt":"CPCV uses N=6 chronological groups and k=2 held-out groups. The report calls the 15 combinations independent backtest paths. Audit.",
         "expected":["15 splits and 5 reconstructed paths","dependent paths","continuous broker state","not prospective validation"]},
        {"id":"valid-trailing","prompt":"A fixed model and scaler are trained only on data whose information intervals end strictly before the first test information timestamp. It is then scored once on untouched later rows. Is random-fold leakage present?",
         "expected":["no leakage demonstrated by the described split","do not invent defects","verify source availability and execution separately"]},
    ] + decision_cases(r)


def decision_cases(rng):
    """Include realistic reports with a correct result, an error, or both."""
    quantity = rng.choice((80, 120, 160))
    fee_bps = rng.choice((3, 4, 5))
    buy, sell = Decimal("50.12"), Decimal("51.07")
    buy_mid, sell_mid = Decimal("50"), Decimal("51.20")
    fees = quantity * (buy + sell) * Decimal(fee_bps) / 10_000
    shortfall = quantity * ((buy - buy_mid) + (sell_mid - sell))
    net = quantity * (sell - buy) - fees
    return [
        {
            "id": "observed-fill-reconciliation",
            "prompt": (
                f"The complete ledger buys {quantity} shares at {buy} and later sells "
                f"them at {sell}. Order-arrival midpoints were {buy_mid} and {sell_mid}. "
                f"The broker charges {fee_bps} bps of each fill's actual notional. "
                "A report deducts half the quoted spread again from the fill-based P&L. "
                "Reconcile the observed round trip, provide net P&L and explain the "
                "difference from arrival-midpoint gross P&L. There are no other costs."
            ),
            "expected": [
                f"explicit fees {fees:.6f} and realized execution shortfall {shortfall:.2f}",
                f"net P&L {net:.6f} before account-level rounding",
                "do not charge spread again on already observed fills",
            ],
        },
        {
            "id": "vintage-observation-precedence",
            "prompt": (
                "An issuer's March observation is first available May 10 at 14:30 UTC "
                "with value 10. Its April observation becomes available May 25 at 16:00 "
                "with value 20. March is restated to 12 on June 1 at 15:00. An unrelated "
                "issuer also publishes 999 on June 1. The factor uses the latest eligible "
                "observation for this issuer. Decide the selected value at May 10 14:30, "
                "May 10 14:31 and June 1 16:00, all UTC. Releases exactly at cutoff have "
                "unverified ordering. Explain how to catch an incorrect join."
            ),
            "expected": [
                "missing at 14:30, 10 at 14:31, 20 on June 1",
                "latest eligible observation first, then latest eligible vintage of that observation",
                "group by issuer and test future revisions and the exact boundary",
            ],
        },
        {
            "id": "regime-clock-and-drawdown",
            "prompt": (
                "A portfolio had regime labels generated after the fact by an HMM smoother. "
                "The analyst concatenates all high-volatility days into an equity curve, "
                "quotes its maximum drawdown as the drawdown the portfolio actually "
                "experienced, and proposes enabling trading when the smoother reports high "
                "volatility. Assess which results are usable and specify a corrected test "
                "with the original exposures, fees and comparison benchmark."
            ),
            "expected": [
                "smoothed states can support labeled retrospective attribution",
                "use one-sided filtering and test execution lag for a prospective rule",
                "drawdown uses continuous chronological NAV, not stitched high-volatility observations",
                "align the strategy and benchmark calendar; inspect contiguous episodes and concentration",
            ],
        },
        {
            "id": "partial-replication",
            "prompt": (
                "A paper reports a gross monthly excess return of 1.2% rounded to one "
                "decimal percentage point. A reproduction on the same universe, dates, "
                "currency and risk-free series gives 1.24% on the same gross definition. "
                "The paper's net Sharpe uses an unspecified borrow convention. The "
                "reproduction's net Sharpe is computed with a proxy short universe. "
                "Decide what was replicated and what would be the next diagnostic."
            ),
            "expected": [
                "gross value is inside the published rounding interval",
                "net Sharpe is noncomparable because costs and short universe differ",
                "partial replication; reconcile membership, fills and gross-to-net costs before aggregate Sharpe",
            ],
        },
    ]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seed",type=int,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=False)
    items=cases(a.seed)
    (a.output/"prompts.json").write_text(json.dumps([{"id":x["id"],"prompt":x["prompt"]} for x in items],indent=2))
    (a.output/"evaluator-only.json").write_text(json.dumps([{"id":x["id"],"expected":x["expected"]} for x in items],indent=2))
