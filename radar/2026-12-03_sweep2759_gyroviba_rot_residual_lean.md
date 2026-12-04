# Sweep #2759 — GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry: Constructive Lean 4 Universal joint BA objective lower bound proving `r_vis^2 + r_gyro^2 >= r_gyro^2` and `>= 0`, certifying gyroscope priors retain strictly positive residual signal even when motion blur zeros visual contrast (`arXiv:2612.03749`)

- **Date (UTC):** 2026-12-04T02:34:43Z
- **Original author(s):** Yuqing Wang, Xiaoji Niu, Yan Wang, Hailiang Tang, Jian Kuang, Tisheng Zhang ([arXiv:2612.03749](https://arxiv.org/abs/2612.03749))
- **Contribution:** `contributions/2026-12-03_gyroviba-rot-residual-lean` (#2684)
- **Verification:** Python `0/0/0` (`922446ae7b9e3013`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal joint BA objective lower bound proving `r_vis^2 + r_gyro^2 >= r_gyro^2` and `>= 0`, certifying gyroscope priors retain strictly positive residual signal even when motion blur zeros visual contrast (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GyroViBA Coupled Visual-Gyroscope Bundle Adjustment Cost Bound) (`0/0/0`):** exact arithmetic audit (`922446ae7b9e3013`).
