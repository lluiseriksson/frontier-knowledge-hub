# Cycle #2077 — SpaVLA Focal-Scaled Depth Calibration & 3D Rigid Back-Projection (`arXiv:2612.11628`)

- **Paper:** Bin Wang, Xinyi Chen, Mengchen Ma, Pingrui Zhang, Weipeng Zhong, Xiaoxu Xu, Jingli Lin, Shuai Yang, Jiafei Cao, Jingbo Wang, Kailin Li, Weinan Zhang, *SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation*, [`arXiv:2612.11628`](https://arxiv.org/abs/2612.11628) (`cs.RO`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_spavla_affine_depth_backprojection.py`](./verify_spavla_affine_depth_backprojection.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SpavlaAffineDepthBackprojection.lean`](./lean/SpavlaAffineDepthBackprojection.lean)

## Verified Core Results
1. **Focal-Scaled Monotonic Affine Depth Calibration (`eq:data_focal_scale`, `eq:data_depth_correction`):** Exact rational checks on `D_hat = (f_x / 300) D_raw`, `D_t = a D_hat + b` proving exact order preservation (`D_1 <= D_2 -> D_t1 <= D_t2`) whenever `f_x > 0`, `a >= 0`.
2. **Rigid-Body Pinhole Back-Projection (`eq:data_backprojection`):** Exact orthogonal rotation norm preservation `||R_BC v||_2^2 = ||v||_2^2` for `p_B = R_{BC}(z K^{-1} u) + t_{BC}` using exact rational Pythagorean Givens rotations.
