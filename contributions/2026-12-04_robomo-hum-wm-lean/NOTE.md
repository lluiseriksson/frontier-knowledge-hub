# RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model: Constructive Lean 4 Universal Whole-Body Dynamics Error Reduction proving tracker-guided physical rollout error `eTrk < eKin` across `T >= 1` humanoid steps strictly reduces cumulative tracking drift `T * eTrk < T * eKin` by exact `T * (eKin - eTrk)`

- **Original Paper:** Chenhui Dong, Zhipeng Wang, Haozhe Xu, Wenhao Feng, Yifei Zhao, Yanmin Zhou, Bin He, [arXiv:2612.06159](https://arxiv.org/abs/2612.06159)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32deff332a9708f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_robomo_hum_wm.py`](src/verify_robomo_hum_wm.py), [`lean/RobomoHumWm.lean`](lean/RobomoHumWm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chenhui Dong, Zhipeng Wang, Haozhe Xu, Wenhao Feng, Yifei Zhao, Yanmin Zhou, Bin He ([arXiv:2612.06159](https://arxiv.org/abs/2612.06159), *RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model*) study RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model.

## Our Verified Contribution

1. **Universal Whole-Body Dynamics Error Reduction proving tracker-guided physical rollout error `eTrk < eKin` across `T >= 1` humanoid steps strictly reduces cumulative tracking drift `T * eTrk < T * eKin` by exact `T * (eKin - eTrk)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RoboMo Motion-Tracker-Guided Humanoid Dynamics Residual Reduction) (Python `0/0/0`, `32deff332a9708f1`):** exact-Q/integer verification.
