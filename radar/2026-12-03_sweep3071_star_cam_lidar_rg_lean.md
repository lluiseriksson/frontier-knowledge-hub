# Sweep #3071 — STAR: Seeing Through Any Rig for Camera-to-LiDAR Rectification: Constructive Lean 4 Universal range-rectification identity proving subtracting camera-triangulated range correction `c` from biased generated LiDAR range `r_true + b` yields `r_true + (b - c)`, recovering exact ground-truth depth `r_true` IFF `c = b` (`arXiv:2612.03675`)

- **Date (UTC):** 2026-12-04T04:50:56Z
- **Original author(s):** Zishen Wang, Runyi Huang, Lei He ([arXiv:2612.03675](https://arxiv.org/abs/2612.03675))
- **Contribution:** `contributions/2026-12-03_star-cam-lidar-rg-lean` (#2980)
- **Verification:** Python `0/0/0` (`cf1a63d18842f228`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal range-rectification identity proving subtracting camera-triangulated range correction `c` from biased generated LiDAR range `r_true + b` yields `r_true + (b - c)`, recovering exact ground-truth depth `r_true` IFF `c = b` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (STAR Multi-Camera LiDAR Range-Rectification Residual Cancellation Identity) (`0/0/0`):** exact arithmetic audit (`cf1a63d18842f228`).
