# Sweep #2894 — Automatic Discovery and Exact Certification of Lyapunov Functions for Homogeneous Sliding-Mode Algorithms: Constructive Lean 4 Universal gain-box convexity theorem proving that if Lyapunov derivative bounds at box endpoints satisfy `d1 <= -1` and `d2 <= -1`, then every integer convex combination `w1 * d1 + w2 * d2` with `w1 + w2 >= 1` (`w1, w2 >= 0`) is strictly negative (`arXiv:2612.02656`)

- **Date (UTC):** 2026-12-04T04:50:23Z
- **Original author(s):** Martin Zapf, Jaime A. Moreno, Martin Horn ([arXiv:2612.02656](https://arxiv.org/abs/2612.02656))
- **Contribution:** `contributions/2026-12-03_sliding-mode-lyap-sos-lean` (#2803)
- **Verification:** Python `0/0/0` (`742be6f7e7107237`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal gain-box convexity theorem proving that if Lyapunov derivative bounds at box endpoints satisfy `d1 <= -1` and `d2 <= -1`, then every integer convex combination `w1 * d1 + w2 * d2` with `w1 + w2 >= 1` (`w1, w2 >= 0`) is strictly negative (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Homogeneous Sliding-Mode Exact Lyapunov Gain-Box Convex Negativity) (`0/0/0`):** exact arithmetic audit (`742be6f7e7107237`).
