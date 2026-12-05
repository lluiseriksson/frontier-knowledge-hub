# Sweep #5901 — A Lagrangian Framework with Faster Ergodic and Nonergodic Convergence Rates for Convex Optimization: Constructive Lean 4 Universal Accelerated-Residual Advantage proving tightened per-epoch Lagrangian residual `eFast < eSlow` aggregated over `1 <= k` epochs strictly improves total error `k * eFast < k * eSlow` by exact `k * (eSlow - eFast)` (`arXiv:2612.04964`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Bosen Zhang, Haiming Song, Xiaowei Pang, Yuran Yang ([arXiv:2612.04964](https://arxiv.org/abs/2612.04964))
- **Contribution:** `contributions/2026-12-04_lagr-fast-ergod-lean` (#5725)
- **Verification:** Python `0/0/0` (`cd561af5fa0bab1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Accelerated-Residual Advantage proving tightened per-epoch Lagrangian residual `eFast < eSlow` aggregated over `1 <= k` epochs strictly improves total error `k * eFast < k * eSlow` by exact `k * (eSlow - eFast)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Faster-Ergodic Lagrangian Convex-Optimization Error-Reduction Law) (`0/0/0`):** exact arithmetic audit (`cd561af5fa0bab1b`).
