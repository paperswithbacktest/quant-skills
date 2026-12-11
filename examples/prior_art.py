"""pwb-find-ideas example: triage catalog prior art before proposing an idea.

Feed it the ``strategies`` list returned by the PWB MCP tool
``search_strategies`` (saved as JSON) and it sorts every hit into what
survived publication, what decayed or failed, and what cannot be judged.

    python examples/prior_art.py hits.json
"""
import json
import sys

THIN = {"short_oos_window", "low_oos_volatility", "no_oos_window"}


def triage(rows, min_oos_years=3.0):
    """Label each catalog row from its in-sample and out-of-sample Sharpe.

    Compares ``isSharpeRatio`` with ``oosSharpeRatio`` (never the unprefixed,
    full-sample Sharpe with ``oos*``) and refuses to judge a thin window.
    """
    out = []
    for row in rows:
        metrics = row.get("metrics") or {}
        is_sharpe = metrics.get("isSharpeRatio")
        oos_sharpe = metrics.get("oosSharpeRatio")
        years = (row.get("oosWindow") or {}).get("years")
        status = (row.get("provenance") or {}).get("status")
        if status != "backtested" or is_sharpe is None:
            label = "no measured figures"
        elif (oos_sharpe is None or years is None or years < min_oos_years
              or THIN & set(row.get("flags") or [])):
            label = "too little out-of-sample"
        elif oos_sharpe <= 0:
            label = "failed after publication"
        elif is_sharpe > 0 and oos_sharpe < 0.5 * is_sharpe:
            label = "decayed"
        else:
            label = "survived"
        out.append({"slug": row.get("slug"), "label": label,
                    "is_sharpe": is_sharpe, "oos_sharpe": oos_sharpe,
                    "oos_years": years})
    order = ["survived", "decayed", "failed after publication",
             "too little out-of-sample", "no measured figures"]
    return sorted(out, key=lambda r: order.index(r["label"]))


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as handle:
        payload = json.load(handle)
    rows = payload.get("strategies", payload) if isinstance(payload, dict) else payload
    for item in triage(rows):
        print(json.dumps(item))
