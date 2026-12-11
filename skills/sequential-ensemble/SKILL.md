---
name: sequential-ensemble
description: Train overlap-aware bagged classifiers and orthogonalized features without mixing training and test information.
---

# Sequential ensemble

Reference: López de Prado, AFML chapters 4, 6 and 8.
If base-model variance or correlated labels justify an ensemble, compare
against a transparent single-model baseline under identical folds.

```python
from pwb.research_ensemble import fit_sequential_bagging, orthogonal_features
from sklearn.pipeline import make_pipeline
model = make_pipeline(orthogonal_features(), base_classifier)
ensemble = fit_sequential_bagging(model, X_train, y_train, train_indicator,
                                  n_estimators=10, seed=42)
p = ensemble.predict_proba(X_test)
```

Check the installed Toolbox API. Build the indicator from training
events only. Each bootstrap resamples positions with replacement and fits
a fresh clone. Preserve draw indices and random seeds. Do not compute
naive OOB confidence from overlapping labels. Handle base learners that
fail on a missing class explicitly; never redraw until favorable.
Standardized PCA is an unfitted transform, not a feature-selection
oracle. Fit and freeze it within each training fold. It need not improve
forecasting. Bound dense memory, number of learners and total trials.
Compare calibrated OOS scores, economic effects and costs; retain final
holdout.
