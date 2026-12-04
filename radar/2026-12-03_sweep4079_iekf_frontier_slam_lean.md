# Sweep #4079 — Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection: Constructive Lean 4 Universal frontier-exploration conservation proving clearing `d <= nFront` frontier cells into mapped space conserves total 3D workspace cells (`(nMap + d) + (nFront - d) + nUnseen = nMap + nFront + nUnseen`) (`arXiv:2612.01506`)

- **Date (UTC):** 2026-12-04T09:45:10Z
- **Original author(s):** Mengya Xu, Shengduo Chen, Xianjia Yu, Liang Zhao, Tomi Westerlund, Shoudong Huang ([arXiv:2612.01506](https://arxiv.org/abs/2612.01506))
- **Contribution:** `contributions/2026-12-04_iekf-frontier-slam-lean` (#3979)
- **Verification:** Python `0/0/0` (`b5b327bb192ec231`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal frontier-exploration conservation proving clearing `d <= nFront` frontier cells into mapped space conserves total 3D workspace cells (`(nMap + d) + (nFront - d) + nUnseen = nMap + nFront + nUnseen`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Invariant-EKF Active-SLAM Frontier Exploration Conservation) (`0/0/0`):** exact arithmetic audit (`b5b327bb192ec231`).
