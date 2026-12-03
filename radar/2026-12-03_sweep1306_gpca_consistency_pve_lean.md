# Sweep #1306 — Generalized PCA & 4th-Moment Consistency: Constructive Lean 4 Universal List-Induction Prefix-Eigenvalue PVE Bounds (0 <= sum(take k xs) <= sum xs) & Zero-Axiom [] 4th-vs-12th Moment & PVE(2) = 17/22 Kernel (`arXiv:2612.01603`)

- **Date (UTC):** 2026-12-03T15:43:28Z
- **Original author(s):** Jianwei Hu, Hongyuan Zhao, Ji Zhu ([arXiv:2612.01603](https://arxiv.org/abs/2612.01603))
- **Contribution:** `contributions/2026-12-03_gpca-consistency-pve-lean` (#1259)
- **Verification:** Python `0/0/0` (`8aa3fced0629cc69`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Leading-`k` Covariance Eigenvalue Prefix PVE Bounds `0 <= PVE(k) <= 1` (Lean 4 `2/2`, `1` axiom-free `[]`):** proves exact inductive prefix bounds.
  - **Exact-Q Spiked-GPCA Audit (`0/0/0`):** validates `6/6` monotone PVE steps and 3x moment relaxation.
