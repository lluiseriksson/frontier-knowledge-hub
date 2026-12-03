# Sweep #727 — Symmetry-Enforced Uniqueness of the Ideal Chern Band in the Kagome Lattice: Constructive Lean 4 Exact lambda_SO^2 = 1/3 Spin-1 Uniqueness, Universal QGT Trace-Determinant Ideal Bound & Zero-Axiom [] Gamma-Spectrum Kernel (`arXiv:2612.01510`)

- **Date (UTC):** 2026-12-03T07:03:04Z
- **Original author(s):** Manato Fujimoto ([arXiv:2612.01510](https://arxiv.org/abs/2612.01510))
- **Contribution:** `contributions/2026-12-03_kagome-ideal-chern-uniqueness-spin1-and-qgt-bound-lean` (#702)
- **Verification:** Python `0/0/0` (`6be56d2530634ee9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Exact `3*lambda_SO^2 = 1` Spin-1 Uniqueness & Universal QGT Ideal-Band Bound (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `det(H(0)) = 0 <-> lambda_SO^2 = 1/3` and `tr(g) >= |Omega|`.
  - **Exact `Q(sqrt(3), i)` 3x3 Kagome Eigenvector & QGT Audit (`0/0/0`):** verifies exact `{+4, 0, -4}` spin-1 eigenvectors and ideal-band QGT saturation.
