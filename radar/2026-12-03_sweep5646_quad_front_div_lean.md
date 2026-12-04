# Sweep #5646 — An Efficient Autonomous Exploration Method based on Frontier and Space Division for Quadrotors: Constructive Lean 4 Universal 3D Map-Volume Conservation proving clearing `1 <= step <= unk` unknown voxels strictly enlarges explored volume `exp < exp + step` while preserving exact map partition `(exp + step) + fr + (unk - step) = exp + fr + unk` (`arXiv:2612.06079`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zhaoqi Wang, Haoxiang Chen, Jinting Liu, Kang Hu ([arXiv:2612.06079](https://arxiv.org/abs/2612.06079))
- **Contribution:** `contributions/2026-12-04_quad-front-div-lean` (#5482)
- **Verification:** Python `0/0/0` (`fc1b8368ccb1c275`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3D Map-Volume Conservation proving clearing `1 <= step <= unk` unknown voxels strictly enlarges explored volume `exp < exp + step` while preserving exact map partition `(exp + step) + fr + (unk - step) = exp + fr + unk` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Quadrotor Frontier Space-Division Map-Volume Exploration Conservation) (`0/0/0`):** exact arithmetic audit (`fc1b8368ccb1c275`).
