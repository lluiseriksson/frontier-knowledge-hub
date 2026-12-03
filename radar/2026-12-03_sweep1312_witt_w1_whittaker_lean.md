# Sweep #1312 — Witt Lie Algebra W_1 & Singular Whittaker Modules: Constructive Lean 4 Universal Exact Witt-Algebra Jacobi Identity ((n-m)*(k-(m+n)) + cyclic = 0 for all m, n, k : Int), Antisymmetry & Zero-Axiom [] sl_2 Subalgebra Kernel (`arXiv:2612.00561`)

- **Date (UTC):** 2026-12-03T15:43:30Z
- **Original author(s):** Efrain Diaz, Dimitar Grantcharov ([arXiv:2612.00561](https://arxiv.org/abs/2612.00561))
- **Contribution:** `contributions/2026-12-03_witt-w1-whittaker-lean` (#1265)
- **Verification:** Python `0/0/0` (`7bb9f9ec278ee4b6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Witt Lie Algebra `W_1` Exact Jacobi Identity & Antisymmetry (Lean 4 `3/3`, `1` axiom-free `[]`):** proves `[e_m, e_n] = (n-m)*e_{m+n}` satisfies Jacobi for all integers.
  - **Exact-Q 343-Triple `W_1` Audit (`0/0/0`):** checks all `343/343` triples in `[-3, 3]^3`.
