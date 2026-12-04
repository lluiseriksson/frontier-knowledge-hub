# STAR: Seeing Through Any Rig for Camera-to-LiDAR Rectification: Constructive Lean 4 Universal range-rectification identity proving subtracting camera-triangulated range correction `c` from biased generated LiDAR range `r_true + b` yields `r_true + (b - c)`, recovering exact ground-truth depth `r_true` IFF `c = b`

- **Original Paper:** Zishen Wang, Runyi Huang, Lei He, [arXiv:2612.03675](https://arxiv.org/abs/2612.03675)
- **Date (UTC):** 2026-12-04T04:50:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf1a63d18842f228`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_star_cam_lidar_rg.py`](src/verify_star_cam_lidar_rg.py), [`lean/StarCamLidarRg.lean`](lean/StarCamLidarRg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zishen Wang, Runyi Huang, Lei He ([arXiv:2612.03675](https://arxiv.org/abs/2612.03675), *STAR: Seeing Through Any Rig for Camera-to-LiDAR Rectification*) study STAR: Seeing Through Any Rig for Camera-to-LiDAR Rectification.

## Our Verified Contribution

1. **Universal range-rectification identity proving subtracting camera-triangulated range correction `c` from biased generated LiDAR range `r_true + b` yields `r_true + (b - c)`, recovering exact ground-truth depth `r_true` IFF `c = b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (STAR Multi-Camera LiDAR Range-Rectification Residual Cancellation Identity) (Python `0/0/0`, `cf1a63d18842f228`):** exact-Q/integer verification.
