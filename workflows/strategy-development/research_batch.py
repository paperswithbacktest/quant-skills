"""Run a funded execution check before spending the development replay budget."""


def execution_passed(receipt, *, require_trade=False):
    """Use the actual runner checks and funding outcome."""
    statuses = receipt["checks"]
    return (
        not receipt["margin"]
        and not receipt["orders"]
        and all(statuses.get(name) == "pass" for name in ("lookahead", "execution", "costs"))
        and (not require_trade or bool(receipt.get("traded_value")))
    )


def compare_after_smoke(candidates, smoke, compare):
    """Run one execution smoke per candidate and compare the passing candidates."""
    receipts = {candidate["id"]: smoke(candidate) for candidate in candidates}
    eligible = [
        candidate for candidate in candidates
        if execution_passed(receipts[candidate["id"]], require_trade=True)
    ]
    return {
        "smokes": receipts,
        "blocked": [candidate["id"] for candidate in candidates if candidate not in eligible],
        "comparison": compare(eligible) if eligible else None,
    }
