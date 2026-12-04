# Sweep #4314 — Detect Then Refine: Image-Derived Geometry for LiDAR Map Updating: Constructive Lean 4 Universal selective-refinement speedup proving refining only `c` changed map regions while skipping `1 <= s` static regions strictly reduces update cost (`c * u < (c + s) * u` for `1 <= u`) (`arXiv:2612.00927`)

- **Date (UTC):** 2026-12-04T12:05:31Z
- **Original author(s):** Chad Lin, Tat-Jun Chin, Sourav Garg, Feras Dayoub ([arXiv:2612.00927](https://arxiv.org/abs/2612.00927))
- **Contribution:** `contributions/2026-12-04_lidar-map-update-lean` (#4211)
- **Verification:** Python `0/0/0` (`c4c4db50e2d03d00`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal selective-refinement speedup proving refining only `c` changed map regions while skipping `1 <= s` static regions strictly reduces update cost (`c * u < (c + s) * u` for `1 <= u`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Detect-Then-Refine Selective LiDAR Map-Update Work Dominance) (`0/0/0`):** exact arithmetic audit (`c4c4db50e2d03d00`).
