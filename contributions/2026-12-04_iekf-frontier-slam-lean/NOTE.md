# Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection: Constructive Lean 4 Universal frontier-exploration conservation proving clearing `d <= nFront` frontier cells into mapped space conserves total 3D workspace cells (`(nMap + d) + (nFront - d) + nUnseen = nMap + nFront + nUnseen`)

- **Original Paper:** Mengya Xu, Shengduo Chen, Xianjia Yu, Liang Zhao, Tomi Westerlund, Shoudong Huang, [arXiv:2612.01506](https://arxiv.org/abs/2612.01506)
- **Date (UTC):** 2026-12-04T09:45:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b5b327bb192ec231`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_iekf_frontier_slam.py`](src/verify_iekf_frontier_slam.py), [`lean/IekfFrontierSlam.lean`](lean/IekfFrontierSlam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengya Xu, Shengduo Chen, Xianjia Yu, Liang Zhao, Tomi Westerlund, Shoudong Huang ([arXiv:2612.01506](https://arxiv.org/abs/2612.01506), *Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection*) study Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection.

## Our Verified Contribution

1. **Universal frontier-exploration conservation proving clearing `d <= nFront` frontier cells into mapped space conserves total 3D workspace cells (`(nMap + d) + (nFront - d) + nUnseen = nMap + nFront + nUnseen`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Invariant-EKF Active-SLAM Frontier Exploration Conservation) (Python `0/0/0`, `b5b327bb192ec231`):** exact-Q/integer verification.
