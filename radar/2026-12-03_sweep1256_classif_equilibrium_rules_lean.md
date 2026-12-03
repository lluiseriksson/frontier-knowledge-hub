# Sweep #1256 — Classification in Equilibrium (Optimal Decision Rules): Constructive Lean 4 Universal Interval-Partition & Binding-Quota Bound (m <= k -> m' <= k + 1), Right-Tailed Threshold Monotonicity & Zero-Axiom [] k=2 Kernel (`arXiv:2612.00375`)

- **Date (UTC):** 2026-12-03T15:43:23Z
- **Original author(s):** Elizabeth Maggie Penn, John W. Patty ([arXiv:2612.00375](https://arxiv.org/abs/2612.00375))
- **Contribution:** `contributions/2026-12-03_classif-equilibrium-rules-lean` (#1209)
- **Verification:** Python `0/0/0` (`3c1a24a7ddfdb11c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Optimal-Classifier Interval Bound `<= k + 1` & Right-Tailed Monotonicity (Lean 4 `3/3`, `1` axiom-free `[]`):** proves exact quota-cut bound.
  - **Exact-Q Equilibrium-Rule Audit (`0/0/0`):** checks `k = 2..9` bounds and `55/55` monotone pairs.
