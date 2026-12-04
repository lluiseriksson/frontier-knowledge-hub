# Integrating Surface Observations and Numerical Weather Prediction Guidance for Wind Gust Nowcasting Using a Tabular Foundation Model: Constructive Lean 4 Universal inverse-variance optimality identity proving any convex weight `(a, d - a)` has MSE `>= vObs * vNwp / (vObs + vNwp)` via exact completion of the square `(a*vObs - (d-a)*vNwp)^2 >= 0`

- **Original Paper:** Chau-Lam Yu, Harish Baki, Sukanta Basu, [arXiv:2612.02711](https://arxiv.org/abs/2612.02711)
- **Date (UTC):** 2026-12-04T02:34:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`92f7a710879f7b06`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_windgust_nwp_blend.py`](src/verify_windgust_nwp_blend.py), [`lean/WindgustNwpBlend.lean`](lean/WindgustNwpBlend.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chau-Lam Yu, Harish Baki, Sukanta Basu ([arXiv:2612.02711](https://arxiv.org/abs/2612.02711), *Integrating Surface Observations and Numerical Weather Prediction Guidance for Wind Gust Nowcasting Using a Tabular Foundation Model*) study Integrating Surface Observations and Numerical Weather Prediction Guidance for Wind Gust Nowcasting Using a Tabular Foundation Model.

## Our Verified Contribution

1. **Universal inverse-variance optimality identity proving any convex weight `(a, d - a)` has MSE `>= vObs * vNwp / (vObs + vNwp)` via exact completion of the square `(a*vObs - (d-a)*vNwp)^2 >= 0` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Surface-Observation and NWP Wind-Gust Nowcasting Optimal Variance Blending) (Python `0/0/0`, `92f7a710879f7b06`):** exact-Q/integer verification.
