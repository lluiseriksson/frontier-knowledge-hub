# Sweep #2986 — Recovery-Aware Energy-Limiting Control Barrier Functions for Input-Constrained Quadrotors: Constructive Lean 4 Universal thrust-saturation tradeoff proving that under total actuator cap `t_lat + t_vert <= t_max`, increasing urgent lateral braking `t_lat1 <= t_lat2 <= t_max` strictly reduces available vertical lift headroom (`t_max - t_lat2 <= t_max - t_lat1`) (`arXiv:2612.00945`)

- **Date (UTC):** 2026-12-04T04:50:41Z
- **Original author(s):** WangYang Liu, Shuling Wang ([arXiv:2612.00945](https://arxiv.org/abs/2612.00945))
- **Contribution:** `contributions/2026-12-03_quad-cbf-tilt-lift-lean` (#2895)
- **Verification:** Python `0/0/0` (`3bf37584839d9315`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal thrust-saturation tradeoff proving that under total actuator cap `t_lat + t_vert <= t_max`, increasing urgent lateral braking `t_lat1 <= t_lat2 <= t_max` strictly reduces available vertical lift headroom (`t_max - t_lat2 <= t_max - t_lat1`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Input-Constrained Quadrotor CBF Lateral-Braking vs Vertical-Lift Margin Bound) (`0/0/0`):** exact arithmetic audit (`3bf37584839d9315`).
