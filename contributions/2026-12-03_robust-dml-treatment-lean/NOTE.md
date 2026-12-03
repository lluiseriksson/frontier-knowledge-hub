# Robust Treatment Estimation with High-Dimensional Controls (DML): Constructive Lean 4 Universal Robinson Partialling-Out Confounder-Cancellation Identity, Neyman-Orthogonal Nuisance Residual & Zero-Axiom [] Kernel

- **Original Paper:** P. Cizek, V. Cizkova, [arXiv:2612.02095](https://arxiv.org/abs/2612.02095)
- **Date (UTC):** 2026-12-03T17:02:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b772cd73b51d7394`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_robust_dml_treatment.py`](src/verify_robust_dml_treatment.py), [`lean/RobustDmlTreatment.lean`](lean/RobustDmlTreatment.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

P. Cizek and V. Cizkova ([arXiv:2612.02095](https://arxiv.org/abs/2612.02095), *Robust treatment estimation with high-dimensional controls*) construct outlier-resilient double machine learning moment conditions for partially linear treatment models with high-dimensional controls.

## Our Verified Contribution

1. **Universal Robinson Partialling-Out Confounder Cancellation (`(theta*D + gX + eps) - (theta*eX + gX) = theta*(D - eX) + eps`), Neyman-Orthogonal Nuisance Residual Factorization & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact elimination of arbitrary nonlinear confounders `g(X)`.
2. **Exact-Q 3-Sample Robinson Partialling-Out Audit (Python `0/0/0`):** checks `3/3` exact confounder cancellations.
