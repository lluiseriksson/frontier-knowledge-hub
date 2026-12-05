# Sweep #5684 — RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model: Constructive Lean 4 Universal Whole-Body Dynamics Error Reduction proving tracker-guided physical rollout error `eTrk < eKin` across `T >= 1` humanoid steps strictly reduces cumulative tracking drift `T * eTrk < T * eKin` by exact `T * (eKin - eTrk)` (`arXiv:2612.06159`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Chenhui Dong, Zhipeng Wang, Haozhe Xu, Wenhao Feng, Yifei Zhao, Yanmin Zhou, Bin He ([arXiv:2612.06159](https://arxiv.org/abs/2612.06159))
- **Contribution:** `contributions/2026-12-04_robomo-hum-wm-lean` (#5508)
- **Verification:** Python `0/0/0` (`32deff332a9708f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Whole-Body Dynamics Error Reduction proving tracker-guided physical rollout error `eTrk < eKin` across `T >= 1` humanoid steps strictly reduces cumulative tracking drift `T * eTrk < T * eKin` by exact `T * (eKin - eTrk)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RoboMo Motion-Tracker-Guided Humanoid Dynamics Residual Reduction) (`0/0/0`):** exact arithmetic audit (`32deff332a9708f1`).
