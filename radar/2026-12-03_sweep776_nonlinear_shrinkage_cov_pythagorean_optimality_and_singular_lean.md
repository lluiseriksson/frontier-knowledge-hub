# Sweep #776 — Higher-Order Nonlinear Shrinkage of Covariance & Precision Matrices: Constructive Lean 4 Universal Frobenius-Projection Pythagorean Optimality & Zero-Axiom [] Singular 4x4 Degree-0/1/2 Gain Kernel (`arXiv:2612.04254`)

- **Date (UTC):** 2026-12-03T08:16:18Z
- **Original author(s):** Taras Bodnar, Alexis Derumigny & Nestor Parolya ([arXiv:2612.04254](https://arxiv.org/abs/2612.04254))
- **Contribution:** `contributions/2026-12-03_nonlinear-shrinkage-cov-pythagorean-optimality-and-singular-lean` (#748)
- **Verification:** Python `0/0/0` (`70ffd4deefdd33fa`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Frobenius Pythagorean Optimality & Zero-Axiom `[]` Singular-4x4 Gain Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `err_2 <= 25/9 < 139/42 < 27/4` on singular `S`.
  - **Exact Rational Matrix-Polynomial Normal-Equation Audit (`0/0/0`):** verifies `tr(S^k R_p) = 0` and strict degree-2 gain on singular and full-rank 4x4 matrices.
