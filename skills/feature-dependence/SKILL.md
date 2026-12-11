---
name: feature-dependence
description: Diagnose redundant features using discrete information measures and distance correlation in training data.
---

# Feature dependence

References: AFML chapters 8 and 18; Székely et al. (2007).
Inspect aligned training-only samples; preserve the data calendar.
Learn symbolic encodings and thresholds in the training fold.

```python
from pwb.research_dependence import (
    mutual_information, variation_of_information, distance_correlation,
)
mi = mutual_information(symbols_a, symbols_b)
vi = variation_of_information(symbols_a, symbols_b, normalized=True)
dc = distance_correlation(feature_a, feature_b, max_observations=2000)
```

Check installed API. MI/VI use discrete empirical counts in bits;
normalized VI divides by joint entropy. Distance correlation is the
biased sample statistic with quadratic memory. None of these functions
returns a significance test for serially dependent financial observations.
Use them to identify candidate redundant groups and compare MDI, MDA, SFI
or an orthogonal transform inside purged development folds. Do not pick a
feature based on its final-test relationship with outcomes. Report
finite-sample sensitivity and economically interpretable groups.
