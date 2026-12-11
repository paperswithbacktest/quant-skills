---
name: nested-model-selection
description: Tune models inside trailing purged folds, calibrate binary probabilities on OOF predictions and preserve the final holdout.
---

# Nested model selection

References: López de Prado, AFML chapters 7–10. Choose the decision and
score in advance. If probability drives exposure, report log loss, Brier
score and reliability; a thresholded decision needs an appropriate
precision/recall or economic utility analysis. Avoid accuracy alone for
imbalanced labels.

```python
from pwb.research_model_selection import (
    purged_walk_forward, nested_walk_forward, calibrate_binary,
)
folds = purged_walk_forward(starts, ends, n_splits=4)
evidence = nested_walk_forward(estimator, X, y, starts, ends,
    param_grid=declared_grid, scoring="neg_log_loss",
    outer_splits=4, inner_splits=3, max_candidates=30)
# Pass only an outer training fold with a fixed base estimator:
calibrated = calibrate_binary(fixed_estimator, X_train, y_train,
                              starts_train, ends_train)
```

Check installed API. The outer folds are development evaluation, not the
final holdout. The fixed grid is exhaustive and bounded; if a search space
is large, predeclare a seeded finite candidate set before running. Keep all
preprocessing in cloneable sklearn pipelines. Purging removes training
information ending at or after the test start. A trailing split has no
post-test training rows, so a post-test embargo is not needed mechanically.
The binary sigmoid calibrator trains on OOF probabilities from trailing
folds, then refits the fixed base model on training data; it is not an
automatic joint nested selection/calibration pipeline. Keep its input
outside the outer test. Apply sample-weighted fit and scoring only when
the actual estimator and validation protocol support them; this reference
API is unweighted. Record candidate and fold counts and all failures.
Never tune using final evaluation results.
