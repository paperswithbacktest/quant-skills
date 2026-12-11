---
name: feature-importance
description: Measure MDA-style permutation, single-feature and impurity importance using purged financial validation.
---

# Feature importance

Reference: López de Prado, AFML chapter 8. Define the decision, feature and
label information intervals, explicit scorer and untouched final holdout.
All fitted preprocessing must live inside a cloneable sklearn estimator
or pipeline. Never choose features on the final holdout.

```python
from pwb.research_importance import purged_feature_importance
result = purged_feature_importance(
    estimator, X, y, cv, scoring="balanced_accuracy",
    method="permutation", seed=42)
```

Check the installed Toolbox API first. The cv must be a PurgedCombinatorialCV
aligned to positional X/y rows; each split refits the estimator. Permutation
is held-out score drop, single is the held-out raw score of a model using
one column, and impurity requires a fitted model exposing one importance
per original input feature. Do not equate these measures or treat them as
causal effects. Correlated features can substitute for each other; ordinary
permutation can destroy dependence and yield unrealistic feature vectors.
Report split-level distributions and sensitivity, not iid standard errors
over dependent folds. Re-evaluate the frozen feature selection in independent
validation. Record estimator, scorer, seeds, fit budget, and all attempted
feature sets.
