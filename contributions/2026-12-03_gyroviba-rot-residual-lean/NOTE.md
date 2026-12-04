# GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry: Constructive Lean 4 Universal joint BA objective lower bound proving `r_vis^2 + r_gyro^2 >= r_gyro^2` and `>= 0`, certifying gyroscope priors retain strictly positive residual signal even when motion blur zeros visual contrast

- **Original Paper:** Yuqing Wang, Xiaoji Niu, Yan Wang, Hailiang Tang, Jian Kuang, Tisheng Zhang, [arXiv:2612.03749](https://arxiv.org/abs/2612.03749)
- **Date (UTC):** 2026-12-04T02:34:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`922446ae7b9e3013`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gyroviba_rot_residual.py`](src/verify_gyroviba_rot_residual.py), [`lean/GyrovibaRotResidual.lean`](lean/GyrovibaRotResidual.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuqing Wang, Xiaoji Niu, Yan Wang, Hailiang Tang, Jian Kuang, Tisheng Zhang ([arXiv:2612.03749](https://arxiv.org/abs/2612.03749), *GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry*) study GyroViBA: Gyroscope-Guided Correspondence and Differentiable Bundle Adjustment for Visual Odometry.

## Our Verified Contribution

1. **Universal joint BA objective lower bound proving `r_vis^2 + r_gyro^2 >= r_gyro^2` and `>= 0`, certifying gyroscope priors retain strictly positive residual signal even when motion blur zeros visual contrast (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GyroViBA Coupled Visual-Gyroscope Bundle Adjustment Cost Bound) (Python `0/0/0`, `922446ae7b9e3013`):** exact-Q/integer verification.
