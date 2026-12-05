# Rapid Corrections of Ensemble Forecasts using Radar Imagery - Preemptive Forecasting Using Flow-dependent Covariance Localization: Constructive Lean 4 Universal Localization-Error Reduction proving localized forecast variance `eTot` decomposed into signal-preserving core `eLoc` and spurious long-range sampling noise suppressed `1 <= eRes` (`eLoc + eRes = eTot`) satisfies `eLoc < eTot` and `eTot - eLoc = eRes`.

- **Original Paper:** Jordan P. Brook, Craig H. Bishop, Alain Protat, [arXiv:2611.34977](https://arxiv.org/abs/2611.34977)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f3488833d156db27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_radar_cov_loc.py`](src/verify_radar_cov_loc.py), [`lean/RadarCovLoc.lean`](lean/RadarCovLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jordan P. Brook, Craig H. Bishop, Alain Protat ([arXiv:2611.34977](https://arxiv.org/abs/2611.34977), *Rapid Corrections of Ensemble Forecasts using Radar Imagery - Preemptive Forecasting Using Flow-dependent Covariance Localization*) study Rapid Corrections of Ensemble Forecasts using Radar Imagery - Preemptive Forecasting Using Flow-dependent Covariance Localization.

## Our Verified Contribution

1. **Universal Localization-Error Reduction proving localized forecast variance `eTot` decomposed into signal-preserving core `eLoc` and spurious long-range sampling noise suppressed `1 <= eRes` (`eLoc + eRes = eTot`) satisfies `eLoc < eTot` and `eTot - eLoc = eRes`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Flow-Dependent Covariance Localization Radar-Ensemble Variance Reduction) (Python `0/0/0`, `f3488833d156db27`):** exact-Q/integer verification.
