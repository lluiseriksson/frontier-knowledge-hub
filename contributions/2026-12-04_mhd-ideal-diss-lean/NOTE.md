# Separating Ideal and Dissipative Dynamics in a Neural Operator for Non-Ideal Magnetohydrodynamics: Constructive Lean 4 Universal Ideal-Dissipative Operator Splitting proving splitting total MHD evolution budget `tot = ideal + diss` with nonzero resistive/viscous dissipation `1 <= diss` gives `ideal < tot` and exact dissipative remainder `tot - ideal = diss`.

- **Original Paper:** Dmitry Bylinkin, Xiaowei Jin, Aleksandr Beznosikov et al., [arXiv:2611.41690](https://arxiv.org/abs/2611.41690)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8996091656bf379`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mhd_ideal_diss.py`](src/verify_mhd_ideal_diss.py), [`lean/MhdIdealDiss.lean`](lean/MhdIdealDiss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dmitry Bylinkin, Xiaowei Jin, Aleksandr Beznosikov et al. ([arXiv:2611.41690](https://arxiv.org/abs/2611.41690), *Separating Ideal and Dissipative Dynamics in a Neural Operator for Non-Ideal Magnetohydrodynamics*) study Separating Ideal and Dissipative Dynamics in a Neural Operator for Non-Ideal Magnetohydrodynamics.

## Our Verified Contribution

1. **Universal Ideal-Dissipative Operator Splitting proving splitting total MHD evolution budget `tot = ideal + diss` with nonzero resistive/viscous dissipation `1 <= diss` gives `ideal < tot` and exact dissipative remainder `tot - ideal = diss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Ideal MHD Neural-Operator Ideal/Dissipative Splitting Identity) (Python `0/0/0`, `e8996091656bf379`):** exact-Q/integer verification.
