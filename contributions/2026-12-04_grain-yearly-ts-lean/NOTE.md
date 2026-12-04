# The Price of Generality in Time Series Foundation Models: GRAIN for Yearly Forecasting: Constructive Lean 4 Universal Price-of-Generality Error Bound proving that when generalist excess error `price >= 1` (`eGrain + price = eGen`) holds across `nSer >= 1` yearly series, aggregate error strictly favors GRAIN `nSer * eGrain < nSer * eGen`

- **Original Paper:** Xueying Long, Che-Yu Wu, Angus Dempster, Daniel F. Schmidt, Christoph Bergmeir, [arXiv:2612.05032](https://arxiv.org/abs/2612.05032)
- **Date (UTC):** 2026-12-04T19:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61ac7da23b93fb44`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grain_yearly_ts.py`](src/verify_grain_yearly_ts.py), [`lean/GrainYearlyTs.lean`](lean/GrainYearlyTs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xueying Long, Che-Yu Wu, Angus Dempster, Daniel F. Schmidt, Christoph Bergmeir ([arXiv:2612.05032](https://arxiv.org/abs/2612.05032), *The Price of Generality in Time Series Foundation Models: GRAIN for Yearly Forecasting*) study The Price of Generality in Time Series Foundation Models: GRAIN for Yearly Forecasting.

## Our Verified Contribution

1. **Universal Price-of-Generality Error Bound proving that when generalist excess error `price >= 1` (`eGrain + price = eGen`) holds across `nSer >= 1` yearly series, aggregate error strictly favors GRAIN `nSer * eGrain < nSer * eGen` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GRAIN Yearly Forecasting Specialized-vs-Generalist Error Dominance Bound) (Python `0/0/0`, `61ac7da23b93fb44`):** exact-Q/integer verification.
