---
name: entropy-features
description: Measure discrete Shannon and conditional entropy as causal financial state features.
---

# Entropy features

Reference: López de Prado, AFML chapter 18. Define a finite symbolic alphabet
(e.g. return sign or training-only quantile bins), timestamp availability,
window length and order. Fit encoding exclusively on training data. Do not
discretize prices using full-sample quantiles.

```python
from pwb.research_microstructure import shannon_entropy, conditional_entropy
h = shannon_entropy(symbols)
h_cond = conditional_entropy(symbols, order=1)
```

Check installed API. Both outputs are in bits; the conditional estimator
uses matching joint/context counts over complete windows. Large alphabets
or high orders relative to sample size bias plug-in estimates downward.
These are not Lempel–Ziv/Kontoyiannis entropy-rate implementations.
Compute using trailing observations only, compare simple baselines and
sensitivity to encoding/window choices, and preserve the final holdout.
Entropy is a descriptive state statistic, not evidence of alpha.
