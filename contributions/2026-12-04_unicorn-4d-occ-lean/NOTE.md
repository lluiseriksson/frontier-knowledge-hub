# UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving: Constructive Lean 4 Universal 4D-Occupancy Tensor Monotonicity proving scaling 3D spatial voxel resolution `v1 <= v2` and forecasting horizon `t1 <= t2` monotonically scales total 4D occupancy queries `v1 * t1 <= v2 * t2`

- **Original Paper:** Yuxiang Yang, Jiaru Zhong, Huaiyuan Xu, Junliang Chen, Yi Wang, Lap-Pui Chau, [arXiv:2612.05416](https://arxiv.org/abs/2612.05416)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1918e093309931e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unicorn_4d_occ.py`](src/verify_unicorn_4d_occ.py), [`lean/Unicorn4dOcc.lean`](lean/Unicorn4dOcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxiang Yang, Jiaru Zhong, Huaiyuan Xu, Junliang Chen, Yi Wang, Lap-Pui Chau ([arXiv:2612.05416](https://arxiv.org/abs/2612.05416), *UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving*) study UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving.

## Our Verified Contribution

1. **Universal 4D-Occupancy Tensor Monotonicity proving scaling 3D spatial voxel resolution `v1 <= v2` and forecasting horizon `t1 <= t2` monotonically scales total 4D occupancy queries `v1 * t1 <= v2 * t2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UniCORN 4D-Occupancy Spatiotemporal Volume-Horizon Scaling Monotonicity) (Python `0/0/0`, `a1918e093309931e`):** exact-Q/integer verification.
