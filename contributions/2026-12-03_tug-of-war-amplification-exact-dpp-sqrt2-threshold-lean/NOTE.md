# Boundedness of Game Value for Tug-of-War with Amplification: Constructive Lean 4 Exact Rational DPP Closed Form, Sharp sqrt(2) Positivity Wall & Zero-Axiom [] Supercritical Flip

- **Original Paper:** Jeongmin Han, [arXiv:2612.03523](https://arxiv.org/abs/2612.03523)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7624d2d553fce4f9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_tug_of_war_amplification.py`](src/verify_tug_of_war_amplification.py), [`lean/TugOfWarAmplification.lean`](lean/TugOfWarAmplification.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jeongmin Han ([arXiv:2612.03523](https://arxiv.org/abs/2612.03523), *On boundedness of the game value function for tug-of-war with amplification*) investigates boundedness of functions satisfying a dynamic programming principle for stochastic tug-of-war with per-turn amplification, proving boundedness when the amplification rate is sufficiently low.

## Our Verified Contribution

1. **Exact All-Rational 1D Amplified-Tug-of-War DPP Closed Form, Sharp `lam < sqrt(2)` Positivity Wall & Zero-Axiom `[]` Supercritical Flip (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively for EVERY rational amplification rate `lam = p/q`: (a) exact closed-form DPP solution `(U_1, U_2, U_3) = (p^3, 2*p^2*q, p*(4*q^2 - p^2))` with denominator `D = 4*q*(2*q^2 - p^2)` satisfies ALL THREE interior DPP equations `2*q*U_k = p*(U_{k-1} + U_{k+1})` identically; (b) strict positivity and finiteness of `U_1, U_2, U_3, D` throughout the entire subcritical regime `0 < p^2 < 2*q^2` (`lam < sqrt(2) = sec(pi/4)`); and (c) **ZERO-AXIOM `[]`** exact recovery of harmonic `[0, 1/4, 1/2, 3/4, 1]` at `lam = 1` vs determinant sign flip `-1 < 0` at supercritical `lam = 3/2`.
2. **35-Rate Closed-Form DPP & General `N = 3..8` Chebyshev Determinant Audit (Python `0/0/0`):** Verifies the exact Chebyshev determinant law `det(I - (lam/2)*A_{N-1}) = (lam/2)^{N-1} U_{N-1}(1/lam)`, 35 subcritical rates on `N = 4`, supercritical sign flip `u_2 = -9/2 < 0` at `lam = 3/2`, and exact bounded positive solutions at `lam = 1 + 1/(2*N^2)` for `N = 3..8`.
