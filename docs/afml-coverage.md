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
| Standard activity bars, filters | Tick/volume/notional bars and CUSUM merged (Toolbox #139) | Adaptive imbalance/run bars in Toolbox [#144](https://github.com/paperswithbacktest/pwb-toolbox/pull/144); streaming and time bars remain |
| Labeling | Triple barrier, meta-labels merged | Additional labeling conventions and event selection validation |
| Sampling / sample weights | Sequential bootstrap, average uniqueness, event indicator and return attribution merged; time-decay factors in [#141](https://github.com/paperswithbacktest/pwb-toolbox/pull/141) (see PR for status) | Scalable sparse implementation, ensemble integration |
| Features | Fixed-width fractional difference merged | Stationarity order selection, advanced features |
| CV | Purged/CPCV and synthetic Tradewind integration merged | Nested walk-forward tuning and OOF sigmoid calibration in #144; prospective benchmarks remain |
| Backtest statistics | PSR, DSR, PBO/CSCV merged | Effective trials sensitivity, track record, drawdown and additional corrections |
| Bet sizing | Probability sizing merged (#139) | Concurrent bets, dynamic sizing, calibration and reserve/mixture methods |
| Allocation | Long-only HRP merged | Fixed-cut volatility HERC-style and nested minimum-variance NCO-style in #145; full HERC/NCO, CLA and automatic risk/covariance selection remain |
| Feature importance / ensemble | MDI/MDA/SFI with purged folds merged (#140) | Standardized PCA and sequential bagging in [#145](https://github.com/paperswithbacktest/pwb-toolbox/pull/145); nested tuning in #144 |
| Structural breaks | Fixed-break Chow and BSADF statistics in [#141](https://github.com/paperswithbacktest/pwb-toolbox/pull/141) (see PR for status) | Critical-value calibration, structural CUSUM, additional tests |
| Microstructure / entropy | Tick rule, Roll, Amihud, discrete Shannon and conditional entropy merged (#140) | Corwin–Schultz, Kyle, advanced entropy and feature generators |
| Dependence / clustering | Discrete MI/VI and distance correlation in #145 | Advanced information estimators, clustering diagnostics |
| Online allocation | Inventory only | Explicit scope and independent evaluation of each portfolio algorithm |
| Multi-product / datasets / utilities | Inventory only | Reuse existing PWB and Tradewind where appropriate, avoid duplicating generic infrastructure |

The source fork also contains datasets, tests and utility modules. Their
presence does not imply they should be ported or publicly redistributed.
Prioritize scientific validation, time integrity and evidence of usefulness
to research agents. Synthetic tests validate numerical and execution
mechanics; they are not evidence of an economic edge or improved agents.

External reference candidate: [nutdnuy/afml-book-skill](https://github.com/nutdnuy/afml-book-skill), chapter-by-chapter AFML skill. License not established; link only, no text copied. Consider for comparative evaluation only when rights permit.

The independently authored `afml-research-workflow` skill connects the methods into one decision process, with references to chapters rather than reproducing external text. Skills check installed numerical APIs; PRs linked in this table are authoritative for merge status.
