# Sweep #4930 — Learning Visual Navigation Policies through Differentiable Motion Prediction: Constructive Lean 4 Universal Collision-Free Clearance Persistence proving that when motion-prediction envelope `rPred` plus robot footprint `rBot` stays within obstacle clearance `dObs` (`rPred + rBot <= dObs`), tightening prediction error `rPred' <= rPred` preserves safety `rPred' + rBot <= dObs` (`arXiv:2612.04842`)

- **Date (UTC):** 2026-12-04T18:59:20Z
- **Original author(s):** Longrui Yang, Nianjin Ye, Zhenyu Hou, Bo Yang, Bingling Huang, Yang Ren, Lei Hao, Lanpeng Jia ([arXiv:2612.04842](https://arxiv.org/abs/2612.04842))
- **Contribution:** `contributions/2026-12-04_diff-mot-visnav-lean` (#4784)
- **Verification:** Python `0/0/0` (`936056abe346e9e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Collision-Free Clearance Persistence proving that when motion-prediction envelope `rPred` plus robot footprint `rBot` stays within obstacle clearance `dObs` (`rPred + rBot <= dObs`), tightening prediction error `rPred' <= rPred` preserves safety `rPred' + rBot <= dObs` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Differentiable Motion-Prediction Visual-Navigation Collision-Free Clearance Bound) (`0/0/0`):** exact arithmetic audit (`936056abe346e9e1`).
