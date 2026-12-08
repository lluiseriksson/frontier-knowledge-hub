# Cycle #2061 — Repeat-Anchored Nuisance Regression Bias Correction (`arXiv:2612.11585`)

- **Paper:** Cheney Tsai, Ethan Ma, Yung-Chang Ma, Jheng-he Jhuang, *Mobile 3-D Facial Phenotyping for Severe Obstructive Sleep Apnea: Prediction Model Development and Repeatability Assessment*, [`arXiv:2612.11585`](https://arxiv.org/abs/2612.11585) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_nuisance_regression_bias_correction.py`](./verify_nuisance_regression_bias_correction.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/NuisanceRegressionBiasCorrection.lean`](./lean/NuisanceRegressionBiasCorrection.lean)

## Verified Core Results
1. **Repeat-Anchored Nuisance Correction (`eq:correction`):** Exact verification of `z^* = T(z) - (T(q) - q_0)^T beta`:
   - Zero-bias fixed-point identity `T(q) = q_0 -> z^* = T(z)`.
   - Exact nuisance cancellation under paired linear confounding shifts `T(z) -> T(z) + delta^T beta`, `T(q) -> T(q) + delta`.
   - Linear superposition across `3`-dimensional auxiliary geometry vectors `q in Q^3`.
