# Stability thresholds for the two-dimensional plane Poiseuille flow: Constructive Lean 4 Universal Poiseuille Transition Margin proving initial shear perturbation `eInit < eThr` below the viscosity-scaled threshold maintains positive stability margin `1 <= eThr - eInit` with exact sum `eInit + (eThr - eInit) = eThr`

- **Original Paper:** Xiaokai Chen, [arXiv:2612.05218](https://arxiv.org/abs/2612.05218)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6917cda88dc655b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_poiseuille_2d_st.py`](src/verify_poiseuille_2d_st.py), [`lean/Poiseuille2dSt.lean`](lean/Poiseuille2dSt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaokai Chen ([arXiv:2612.05218](https://arxiv.org/abs/2612.05218), *Stability thresholds for the two-dimensional plane Poiseuille flow*) study Stability thresholds for the two-dimensional plane Poiseuille flow.

## Our Verified Contribution

1. **Universal Poiseuille Transition Margin proving initial shear perturbation `eInit < eThr` below the viscosity-scaled threshold maintains positive stability margin `1 <= eThr - eInit` with exact sum `eInit + (eThr - eInit) = eThr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Plane-Poiseuille Flow Subcritical Stability-Threshold Margin) (Python `0/0/0`, `6917cda88dc655b4`):** exact-Q/integer verification.
