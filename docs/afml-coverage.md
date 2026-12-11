# AFML and mlfinlab functional coverage

Source: Marcos López de Prado, *Advances in Financial Machine Learning*
(Wiley, 2018), and functional inventory of the PWB mlfinlab fork at
https://github.com/paperswithbacktest/mlfinlab/tree/master/mlfinlab.
This is a method-level roadmap, not a promise of API compatibility or a
complete port of the fork. The fork's license restricts its code: use
published mathematical definitions and independently written implementations.
Check individual method provenance and licensing; do not copy source, tests
or documentation from the restrictive fork.

| Area | PWB implementation/status | Remaining work |
|---|---|---|
| Standard activity bars, filters | Tick/volume/notional bars and CUSUM merged (Toolbox #139) | Time bars, adaptive imbalance/run bars, streaming and calibration |
| Labeling | Triple barrier, meta-labels merged | Additional labeling conventions and event selection validation |
| Sampling / sample weights | Sequential bootstrap, average uniqueness, event indicator and return attribution merged; time-decay factors merged ([#141](https://github.com/paperswithbacktest/pwb-toolbox/pull/141)) | Scalable sparse implementation, ensemble integration |
| Features | Fixed-width fractional difference merged | Stationarity order selection, advanced features |
| CV | Purged/CPCV and synthetic Tradewind integration merged; nested tuning example in financial-ml-validation | Prospective benchmarks |
| Backtest statistics | PSR, DSR, PBO/CSCV merged | Effective trials sensitivity, track record, drawdown and additional corrections |
| Bet sizing | Probability sizing merged (#139) | Concurrent bets, dynamic sizing, calibration and reserve/mixture methods |
| Allocation | Long-only HRP merged | HERC, NCO, CLA, risk/covariance estimators |
| Feature importance / ensemble | MDI/MDA/SFI with purged folds merged (#140) | Orthogonal features, sequential bagging, nested tuning |
| Structural breaks | Fixed-break Chow and BSADF statistics merged ([#141](https://github.com/paperswithbacktest/pwb-toolbox/pull/141)) | Critical-value calibration, structural CUSUM, additional tests |
| Microstructure / entropy | Tick rule, Roll, Amihud, discrete Shannon and conditional entropy merged (#140) | Corwin–Schultz, Kyle, advanced entropy and feature generators |
| Dependence / clustering | Planned | Information measures, distances, clustering diagnostics |
| Online allocation | Inventory only | Explicit scope and independent evaluation of each portfolio algorithm |
| Multi-product / datasets / utilities | Inventory only | Reuse existing PWB and Tradewind where appropriate, avoid duplicating generic infrastructure |

The source fork also contains datasets, tests and utility modules. Their
presence does not imply they should be ported or publicly redistributed.
Prioritize scientific validation, time integrity and evidence of usefulness
to research agents. Synthetic tests validate numerical and execution
mechanics; they are not evidence of an economic edge or improved agents.

External reference candidate: [nutdnuy/afml-book-skill](https://github.com/nutdnuy/afml-book-skill), chapter-by-chapter AFML skill. License not established; link only, no text copied. Consider for comparative evaluation only when rights permit.
