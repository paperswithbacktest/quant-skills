"""Generate controlled audit prompts and separate evaluator truth.

Public regression fixtures, not a blind benchmark. Use unseen seeds/variants
in private evaluation and never expose the answer key to the tested agent.
"""
import argparse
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
