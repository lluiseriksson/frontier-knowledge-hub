# Sweep #3043 — MotionCast: Motion Forecasting for Dynamic Memory in Real-Time World Models: Constructive Lean 4 Universal dynamic-entity propagation residual proving `(x + vt * dt) - (x + vh * dt) = (vt - vh) * dt`, eliminating static-memory staleness `vt * dt` identically whenever forecasted velocity tracks true velocity (`vh = vt`) (`arXiv:2612.03795`)

- **Date (UTC):** 2026-12-04T04:50:51Z
- **Original author(s):** Zhiyuan Zhang, Wangguandong Zheng, Yansong Qu, Quanjian Song, Zesong Yang, Anbang Wang ([arXiv:2612.03795](https://arxiv.org/abs/2612.03795))
- **Contribution:** `contributions/2026-12-03_motioncast-dyn-mem-lean` (#2952)
- **Verification:** Python `0/0/0` (`8c99c97a1b23b220`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal dynamic-entity propagation residual proving `(x + vt * dt) - (x + vh * dt) = (vt - vh) * dt`, eliminating static-memory staleness `vt * dt` identically whenever forecasted velocity tracks true velocity (`vh = vt`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MotionCast Dynamic-Memory Kinematic Forecasting Residual Identity) (`0/0/0`):** exact arithmetic audit (`8c99c97a1b23b220`).
