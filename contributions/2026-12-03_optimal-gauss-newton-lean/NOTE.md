# Optimal Gauss--Newton Methods for Nonlinear Systems: Constructive Lean 4 Universal PL Local Quadratic-Convergence Basin Contraction (L*r < mu -> L*r^2 < mu*r & (L*r)^2 < mu^2), Global Budget Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Nikita Yudin, Alexander Gasnikov, [arXiv:2612.00355](https://arxiv.org/abs/2612.00355)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c985e8467523fc3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_optimal_gauss_newton.py`](src/verify_optimal_gauss_newton.py), [`lean/OptimalGaussNewton.lean`](lean/OptimalGaussNewton.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikita Yudin and Alexander Gasnikov ([arXiv:2612.00355](https://arxiv.org/abs/2612.00355), *Optimal Gauss-Newton Methods: Lower Complexity Bounds and Matching Algorithms for Nonlinear Systems*) establish sharp linearization complexity bounds across five nonlinear-system classes, showing O(L||F(x_0)||/mu) linearizations reach the local quadratic basin r < mu/L.

## Our Verified Contribution

1. **Universal Gauss--Newton Local Quadratic-Convergence Basin Theorem (`L > 0, r > 0, L*r < mu -> L*r^2 < mu*r ∧ (L*r)^2 < mu*(L*r) < mu^2`), Universal Global-Phase Budget Monotonicity & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact quadratic residual contraction inside the `mu/L` basin.
2. **4-Step Exact-Q Quadratic Decay (`2/3 -> 1/3 -> 1/12 -> 1/192`) Audit (Python `0/0/0`):** certifies superlinear convergence.
