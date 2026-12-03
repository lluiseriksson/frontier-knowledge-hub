# Sweep #666 — Exact Anti-Ramsey Numbers for k P_4 U t P_2 via Matchings: Constructive Lean 4 Complete All-k >= 2 Crossover Equivalence n >= 5k - 1 & Zero-Axiom [] k = 2, n = 9 Tie (`arXiv:2612.03588`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Ali Ghalavand & Duo-Lei Wang ([arXiv:2612.03588](https://arxiv.org/abs/2612.03588))
- **Contribution:** `contributions/2026-12-03_anti-ramsey-kp4-matchings-all-k-5k-minus-1-crossover-lean` (#650)
- **Verification:** Python `0/0/0` (`74b93f0038a3accd`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Key verified results:**
  - **Complete All-`k >= 2` Crossover Equivalence `B(n, k) >= A(k) <-> n >= 5k - 1` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves Ghalavand-Wang's exact `n >= 5k - 1` threshold for all `k >= 2` and zero-axiom `k = 2, n = 9` tie `16`.
  - **1,005-Case Anti-Ramsey Crossover & Matching Audit (`0/0/0`):** checks 957 `(k, n)` pairs (`k = 2..30`) and 48 matching values.
