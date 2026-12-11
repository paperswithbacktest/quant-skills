---
name: overfitting-detection
description: Detect selection bias and overfitting in a candidate strategy family using PBO, DSR and holdout diagnostics.
---

# Overfitting detection

Use financial-ml-validation for numerical APIs and assumptions. Reconstruct the complete trial log and aligned net excess-return matrix. Check that the selected strategy and all alternatives use the same evaluation grid, cost conventions and benchmark. Include failed trials with valid returns; disclose missing or undefined outcomes.
Compute PSR/DSR and CSCV PBO only if their inputs and assumptions are defensible. Report effective-trial uncertainty, tie handling and sensitivity to block count. Check parameter plateaus, multiple testing, chronological holdout, and negative controls. A threshold crossing is not an approval to trade. Reject or report inconclusive if evidence is inadequate.

When available, use `effective_trial_count` and `dsr_sensitivity` from
`pwb.research_diagnostics` to report full-count and dependence-adjusted
DSR together. Preserve missing attempts in the raw count. Vary correlation
threshold and minimum overlap and report unmeasured columns; missing
correlation does not prove independence. Use minimum track record length
only under its stated moment assumptions. See financial-ml-validation.
