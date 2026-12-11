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
| Standard activity bars, filters | Toolbox PR #139: tick/volume/notional bars and CUSUM; pending merge | Time bars, adaptive imbalance/run bars, streaming and calibration |
| Labeling | Triple barrier, meta-labels merged | Additional labeling conventions and event selection validation |
| Sampling / sample weights | Sequential bootstrap, average uniqueness merged; PR #139 indicator and return attribution | Time decay, scalable sparse implementation, ensemble integration |
| Features | Fixed-width fractional difference merged | Stationarity order selection, advanced features |
| CV | Purged/CPCV and synthetic Tradewind integration merged | Nested tuning, prospective benchmarks |
| Backtest statistics | PSR, DSR, PBO/CSCV merged | Effective trials sensitivity, track record, drawdown and additional corrections |
| Bet sizing | PR #139 probability sizing; pending merge | Concurrent bets, dynamic sizing, calibration and reserve/mixture methods |
| Allocation | Long-only HRP merged | HERC, NCO, CLA, risk/covariance estimators |
| Feature importance / ensemble | Planned | MDI/MDA/SFI with purged folds, orthogonal features, sequential bagging |
| Structural breaks | Planned | Chow, CUSUM structural break tests, SADF; distinguish from event filter |
| Microstructure / entropy | Planned | Tick rule, Roll, Corwin–Schultz, Kyle/Amihud, entropy and feature generators |
| Dependence / clustering | Planned | Information measures, distances, clustering diagnostics |
| Online allocation | Inventory only | Explicit scope and independent evaluation of each portfolio algorithm |
| Multi-product / datasets / utilities | Inventory only | Reuse existing PWB and Tradewind where appropriate, avoid duplicating generic infrastructure |

The source fork also contains datasets, tests and utility modules. Their
presence does not imply they should be ported or publicly redistributed.
Prioritize scientific validation, time integrity and evidence of usefulness
to research agents. Synthetic tests validate numerical and execution
mechanics; they are not evidence of an economic edge or improved agents.
