# Sweep #878 — Minimax Order Estimation of Separated Gaussian Location Mixtures: Constructive Lean 4 Universal 4th-Cumulant Order-Identifiability Law kappa_4 = -2*mu^4 <= 0, Hankel Positivity & Zero-Axiom [] 6th-Cumulant Kernel (`arXiv:2612.04129`)

- **Date (UTC):** 2026-12-03T10:29:45Z
- **Original author(s):** Elisabeth Gassiat, Zacharie Naulet ([arXiv:2612.04129](https://arxiv.org/abs/2612.04129))
- **Contribution:** `contributions/2026-12-03_gaussian-mixture-order-cumulant4-hankel-lean` (#848)
- **Verification:** Python `0/0/0` (`9a66183530d762ad`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 4th-Cumulant Identifiability `kappa_4 = -2*mu^4 <= 0` & Hankel Positivity (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact Gaussian-mixture order separation.
  - **15-Separation `kappa_4/kappa_6` & 3-Component Mixture Audit (`0/0/0`):** confirms exact cumulant ratios distinguishing `K = 1, 2, 3`.
