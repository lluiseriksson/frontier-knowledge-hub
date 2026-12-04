# Sweep #4263 — Penalty-Based Second-Order Predictor-Corrector Splitting Methods for Biot's Consolidation Model: Constructive Lean 4 Universal poroelastic time-stepping accounting proving `N` predictor-corrector splitting steps with decoupled predictor cost `cP` and corrector cost `cC` sum additively (`N * (cP + cC) = N * cP + N * cC`) (`arXiv:2612.01047`)

- **Date (UTC):** 2026-12-04T12:05:20Z
- **Original author(s):** Jijing Zhao, Qi Zhang, Qing Cheng, Shuyu Sun ([arXiv:2612.01047](https://arxiv.org/abs/2612.01047))
- **Contribution:** `contributions/2026-12-04_biot-pc-split-step-lean` (#4160)
- **Verification:** Python `0/0/0` (`5bfe7f75b65f4d62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal poroelastic time-stepping accounting proving `N` predictor-corrector splitting steps with decoupled predictor cost `cP` and corrector cost `cC` sum additively (`N * (cP + cC) = N * cP + N * cC`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Biot-Consolidation Predictor-Corrector Splitting Step Cost Identity) (`0/0/0`):** exact arithmetic audit (`5bfe7f75b65f4d62`).
