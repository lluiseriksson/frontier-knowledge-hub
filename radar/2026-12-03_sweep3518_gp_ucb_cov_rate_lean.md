# Sweep #3518 — Convergence Rates of GP-UCB with Estimated Covariance Parameters: Constructive Lean 4 Universal GP-UCB optimism inequality proving positive exploration width `1 <= beta` and posterior uncertainty `1 <= sigma` yield a strictly optimistic acquisition value (`mu < mu + beta * sigma`) (`arXiv:2612.01049`)

- **Date (UTC):** 2026-12-04T07:17:17Z
- **Original author(s):** Wang Haowei ([arXiv:2612.01049](https://arxiv.org/abs/2612.01049))
- **Contribution:** `contributions/2026-12-03_gp-ucb-cov-rate-lean` (#3417)
- **Verification:** Python `0/0/0` (`aeabf0d40a60520b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal GP-UCB optimism inequality proving positive exploration width `1 <= beta` and posterior uncertainty `1 <= sigma` yield a strictly optimistic acquisition value (`mu < mu + beta * sigma`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Estimated-Covariance GP-UCB Optimism-Margin Bound) (`0/0/0`):** exact arithmetic audit (`aeabf0d40a60520b`).
