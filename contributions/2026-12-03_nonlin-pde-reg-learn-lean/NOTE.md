# Regularized Learning for Partial Differential Equations by Nonlinear-Functional Data: Constructive Lean 4 Universal Tikhonov Minimizer A-Priori Norm & Residual Bounds + Penalty Monotonicity

- **Original Paper:** Qi Ye, [arXiv:2612.01693](https://arxiv.org/abs/2612.01693)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a25f1f6a7946fe97`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_nonlin_pde_reg_learn.py`](src/verify_nonlin_pde_reg_learn.py), [`lean/NonlinPdeRegLearn.lean`](lean/NonlinPdeRegLearn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qi Ye ([arXiv:2612.01693](https://arxiv.org/abs/2612.01693), *Regularized Learning for Partial Differential Equations by Nonlinear-Functional Data*) extend Banach-space regularized learning theory for PDEs from linear to nonlinear-functional local observation data.

## Our Verified Contribution

1. **Universal Tikhonov Minimizer A-Priori Norm & Residual Bounds + Penalty Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Coercive Tikhonov Variational A-Priori Bound Audit (Python `0/0/0`, `a25f1f6a7946fe97`):** exact-Q/integer verification.
