# Sweep #661 — Isoperimetric Inequality for the Generalized Monge-Ampere Eigenvalue: Constructive Lean 4 Amplitude/Dilation Invariance, Quadratic-Ball Legendre Positivity & k-Regime Dichotomy (`arXiv:2612.03481`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Yuxiao Yan, Zhongkai Yu & Feida Jiang ([arXiv:2612.03481](https://arxiv.org/abs/2612.03481))
- **Contribution:** `contributions/2026-12-03_generalized-monge-ampere-eigenvalue-scaling-and-legendre-lean` (#645)
- **Verification:** Python `0/0/0` (`8a1d40cd921e1f31`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Amplitude/Dilation Scaling Invariance, Ball Legendre Positivity & `k`-Dichotomy (Lean 4 `3/3`, `0 Classical.choice`):** proves `c^k*c^n = c^{n+k}`, `(R^n)^2 = R^{2n}`, `2*u^* = r2 + R2 >= R2 > 0`, and `-n < k <= -1 -> n >= 2`.
  - **482-Case Monge-Ampere Scaling & Legendre Audit (`0/0/0`):** audits 280 scaling identities, 147 ball Legendre values, and 55 regime pairs.
