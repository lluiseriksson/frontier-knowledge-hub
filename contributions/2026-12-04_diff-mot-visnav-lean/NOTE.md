# Learning Visual Navigation Policies through Differentiable Motion Prediction: Constructive Lean 4 Universal Collision-Free Clearance Persistence proving that when motion-prediction envelope `rPred` plus robot footprint `rBot` stays within obstacle clearance `dObs` (`rPred + rBot <= dObs`), tightening prediction error `rPred' <= rPred` preserves safety `rPred' + rBot <= dObs`

- **Original Paper:** Longrui Yang, Nianjin Ye, Zhenyu Hou, Bo Yang, Bingling Huang, Yang Ren, Lei Hao, Lanpeng Jia, [arXiv:2612.04842](https://arxiv.org/abs/2612.04842)
- **Date (UTC):** 2026-12-04T18:59:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`936056abe346e9e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diff_mot_visnav.py`](src/verify_diff_mot_visnav.py), [`lean/DiffMotVisnav.lean`](lean/DiffMotVisnav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Longrui Yang, Nianjin Ye, Zhenyu Hou, Bo Yang, Bingling Huang, Yang Ren, Lei Hao, Lanpeng Jia ([arXiv:2612.04842](https://arxiv.org/abs/2612.04842), *Learning Visual Navigation Policies through Differentiable Motion Prediction*) study Learning Visual Navigation Policies through Differentiable Motion Prediction.

## Our Verified Contribution

1. **Universal Collision-Free Clearance Persistence proving that when motion-prediction envelope `rPred` plus robot footprint `rBot` stays within obstacle clearance `dObs` (`rPred + rBot <= dObs`), tightening prediction error `rPred' <= rPred` preserves safety `rPred' + rBot <= dObs` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Differentiable Motion-Prediction Visual-Navigation Collision-Free Clearance Bound) (Python `0/0/0`, `936056abe346e9e1`):** exact-Q/integer verification.
