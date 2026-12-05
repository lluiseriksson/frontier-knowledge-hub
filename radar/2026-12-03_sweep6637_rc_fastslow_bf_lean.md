# Sweep #6637 — Reservoir computing with fast-slow separation for robustly reconstructing bifurcations: Constructive Lean 4 Universal Two-Timescale Reservoir Partition proving `1 <= nFast` fast-decaying and `1 <= nSlow` slow-memory reservoir nodes strictly expand total recurrent state dimension `nFast < nFast + nSlow ∧ nSlow < nFast + nSlow` with exact recovery `(nFast + nSlow) - nFast = nSlow`. (`arXiv:2612.05640`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Satoshi Oishi, Hideyuki Suzuki, Sho Shirasaka ([arXiv:2612.05640](https://arxiv.org/abs/2612.05640))
- **Contribution:** `contributions/2026-12-04_rc-fastslow-bf-lean` (#6376)
- **Verification:** Python `0/0/0` (`734bcb18c5799c4d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Timescale Reservoir Partition proving `1 <= nFast` fast-decaying and `1 <= nSlow` slow-memory reservoir nodes strictly expand total recurrent state dimension `nFast < nFast + nSlow ∧ nSlow < nFast + nSlow` with exact recovery `(nFast + nSlow) - nFast = nSlow`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fast-Slow Separated Reservoir Computing Sub-Population Partition) (`0/0/0`):** exact arithmetic audit (`734bcb18c5799c4d`).
