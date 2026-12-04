# A Discrete-Continuous Mixture Formulation for Diffusion-Based Probabilistic Forecasting of Photovoltaic Power: Constructive Lean 4 Universal mixture-weight normalization proving any zero-irradiance point mass `mZero <= M` pairs with continuous-generation mass `M - mZero` to conserve exact total probability mass `mZero + (M - mZero) = M`

- **Original Paper:** Krzysztof Siwek, [arXiv:2612.01749](https://arxiv.org/abs/2612.01749)
- **Date (UTC):** 2026-12-04T09:44:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e77e70568e25b8e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pv_diff_mix_weight.py`](src/verify_pv_diff_mix_weight.py), [`lean/PvDiffMixWeight.lean`](lean/PvDiffMixWeight.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Krzysztof Siwek ([arXiv:2612.01749](https://arxiv.org/abs/2612.01749), *A Discrete-Continuous Mixture Formulation for Diffusion-Based Probabilistic Forecasting of Photovoltaic Power*) study A Discrete-Continuous Mixture Formulation for Diffusion-Based Probabilistic Forecasting of Photovoltaic Power.

## Our Verified Contribution

1. **Universal mixture-weight normalization proving any zero-irradiance point mass `mZero <= M` pairs with continuous-generation mass `M - mZero` to conserve exact total probability mass `mZero + (M - mZero) = M` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Photovoltaic Discrete-Continuous Mixture Mass Conservation) (Python `0/0/0`, `9e77e70568e25b8e`):** exact-Q/integer verification.
