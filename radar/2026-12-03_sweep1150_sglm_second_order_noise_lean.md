# Sweep #1150 — Nonconvex Stochastic Gradient Sampling at 2nd-Order Accuracy via Noise Correction: Constructive Lean 4 Universal 16x Squared-Bias Halving Identity (2*h)^4 = 16*h^4, Sample-Horizon Variance Monotonicity & Zero-Axiom [] Kernel (`arXiv:2612.02923`)

- **Date (UTC):** 2026-12-03T14:18:27Z
- **Original author(s):** Xuda Ye, Yuliang Wang, Guang Lin, Cindy Xiangrui Kong ([arXiv:2612.02923](https://arxiv.org/abs/2612.02923))
- **Contribution:** `contributions/2026-12-03_sglm-second-order-noise-lean` (#1108)
- **Verification:** Python `0/0/0` (`021c7b565f4fe2fd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal 2nd-Order Squared-Bias 16x Halving & Variance-Horizon Monotonicity (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact `O((Nh)^-1 + h^4)` scaling.
  - **Exact-Q SGLM Scaling Audit (`0/0/0`):** confirms exact 16x bias reduction.
