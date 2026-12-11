# Reproducible research examples

For a working, credential-free numerical and execution example, use the
[Toolbox research workflow](https://github.com/paperswithbacktest/pwb-toolbox/blob/dd5f8eb6b48bd0f7a63076fe68cc58556cca822d/docs/research-workflow.md)
and [its Tradewind integration tests](https://github.com/paperswithbacktest/pwb-toolbox/blob/dd5f8eb6b48bd0f7a63076fe68cc58556cca822d/tests/test_research_tradewind.py).
They run four momentum variants with commissions, PSR/DSR/PBO, and a
separate triple-barrier → meta-label → CPCV → continuous broker workflow.

Example agent request:

> Build a reproducible daily momentum research example with synthetic or
> authorized equity data. Follow afml-research-workflow: specify the economic
> hypothesis and evaluation plan before testing; use Tradewind for actual
> execution; log all variants; apply leakage-aware validation and realistic
> fees; evaluate the final holdout once. Report what you actually measured,
> not estimated metrics, and explicitly list limitations.

For connected research, use the official PWB MCP to discover papers and
datasets, and its backtest guide to reproduce the pinned environment.
Use a separate research environment for newer numerical APIs. No account
is required for synthetic examples. Do not copy premium strategies into
this repository. These examples test mechanisms, not an investment edge.
