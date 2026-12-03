# Reduced Inverse Born Series: Constructive Lean 4 Universal Neumann Telescoping, Universal Cubic Inverse-Born Reversion (mod y^4) & Zero-Axiom [] 2x2 Matrix Kernel

- **Original Paper:** Manabu Machida, John C. Schotland & Jenn-Nan Wang, [arXiv:2612.04097](https://arxiv.org/abs/2612.04097)
- **Date (UTC):** 2026-12-03T09:22:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f556f049a4c77c4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_reduced_inverse_born_series.py`](src/verify_reduced_inverse_born_series.py), [`lean/ReducedInverseBornSeries.lean`](lean/ReducedInverseBornSeries.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manabu Machida, John C. Schotland, and Jenn-Nan Wang ([arXiv:2612.04097](https://arxiv.org/abs/2612.04097), *Analysis of the Reduced Inverse Born Series*) establish convergence and approximation theory for the reduced inverse Born series in inverse scattering.

## Our Verified Contribution

1. **Universal Neumann/Born Series Telescoping Step, Universal Cubic Inverse-Born Power-Series Reversion Theorem (mod `y^4`) & Zero-Axiom `[]` `2x2` Matrix Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively for ANY `(k1, k2, k3)` that `c1=1/k1, c2=-k2/k1^3, c3=(2*k2^2-k1*k3)/k1^5` annihilates the `y^2` and `y^3` terms of `f(x(y))` identically, and certifies `(I-A)(I+A+A^2) = I - A^3` on a `2x2` operator with zero axioms.
2. **Exact `N=1..8` Matrix Neumann Telescoping, 3-Parameter Cubic Reversion & `1`-Norm Contraction Bound Audit (Python `0/0/0`):** verifies `||(I-A)^{-1} - S_8||_1 <= (1/2)^8 / (1/2) = 1/128`.
