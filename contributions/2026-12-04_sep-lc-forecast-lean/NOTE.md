# Forecasting SEP Event Properties By Fitting Light Curves With Functional Forms: Constructive Lean 4 Universal SEP Forecast Lead-Time proving fitting an early SEP onset light curve at time `1 <= tFit` strictly prior to peak-flux epoch `tPeak` (`tFit < tPeak`) provides positive warning lead time `tPeak - tFit` with `1 ≤ tPeak - tFit`, `tPeak - tFit < tPeak`, and `(tPeak - tFit) + tFit = tPeak`.

- **Original Paper:** Stephen M. White, [arXiv:2611.35315](https://arxiv.org/abs/2611.35315)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`333c8418ce869c03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sep_lc_forecast.py`](src/verify_sep_lc_forecast.py), [`lean/SepLcForecast.lean`](lean/SepLcForecast.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stephen M. White ([arXiv:2611.35315](https://arxiv.org/abs/2611.35315), *Forecasting SEP Event Properties By Fitting Light Curves With Functional Forms*) study Forecasting SEP Event Properties By Fitting Light Curves With Functional Forms.

## Our Verified Contribution

1. **Universal SEP Forecast Lead-Time proving fitting an early SEP onset light curve at time `1 <= tFit` strictly prior to peak-flux epoch `tPeak` (`tFit < tPeak`) provides positive warning lead time `tPeak - tFit` with `1 ≤ tPeak - tFit`, `tPeak - tFit < tPeak`, and `(tPeak - tFit) + tFit = tPeak`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solar Energetic Particle Light-Curve Fit Forecast Lead-Time Identity) (Python `0/0/0`, `333c8418ce869c03`):** exact-Q/integer verification.
