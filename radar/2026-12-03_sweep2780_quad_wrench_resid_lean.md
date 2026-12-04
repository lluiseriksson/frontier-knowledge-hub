# Sweep #2780 — Quadrotor External-Wrench Estimation via Physically Structured Residual Learning: Constructive Lean 4 Universal sensorless external-wrench identifiability proving that subtracting exact structured aerodynamic residual `w_aero` from total measured wrench `w_aero + w_ext` recovers `w_ext` with zero absorption error, and any residual mismatch `e` biases the estimate by `-e` (`arXiv:2612.03394`)

- **Date (UTC):** 2026-12-04T02:34:46Z
- **Original author(s):** Xuanang Lei, Yufei Jin, Shuyang Shi, Fangcheng Zhu, Yunfan Ren ([arXiv:2612.03394](https://arxiv.org/abs/2612.03394))
- **Contribution:** `contributions/2026-12-03_quad-wrench-resid-lean` (#2705)
- **Verification:** Python `0/0/0` (`9b3fb5c0fc95e852`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal sensorless external-wrench identifiability proving that subtracting exact structured aerodynamic residual `w_aero` from total measured wrench `w_aero + w_ext` recovers `w_ext` with zero absorption error, and any residual mismatch `e` biases the estimate by `-e` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Quadrotor Physically Structured External-Wrench Exact Separation) (`0/0/0`):** exact arithmetic audit (`9b3fb5c0fc95e852`).
