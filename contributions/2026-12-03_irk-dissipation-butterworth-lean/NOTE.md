# On the Dissipation of Implicit Runge-Kutta methods: Constructive Lean 4 Universal Gauss-1 A-Stability Identity ((2-x)^2-(2+x)^2=-8x>0) & Radau-2 L-Stability Damping

- **Original Paper:** Sreeram Shankar, [arXiv:2612.01975](https://arxiv.org/abs/2612.01975)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`967f1fb2d1d367bc`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_irk_dissipation_butterworth.py`](src/verify_irk_dissipation_butterworth.py), [`lean/IrkDissipationButterworth.lean`](lean/IrkDissipationButterworth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sreeram Shankar ([arXiv:2612.01975](https://arxiv.org/abs/2612.01975), *On the Dissipation of Implicit Runge-Kutta methods*) derive exact W-transformation dissipation polynomials for Gauss, Radau IIA, Lobatto IIIC, and maximally flat Butterworth Runge-Kutta methods.

## Our Verified Contribution

1. **Universal Gauss-1 A-Stability Identity ((2-x)^2-(2+x)^2=-8x>0) & Radau-2 L-Stability Damping (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Gauss-1 vs Radau-2 Stability Function Audit (Python `0/0/0`, `967f1fb2d1d367bc`):** exact-Q/integer verification.
