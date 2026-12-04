# Sweep #5244 — StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting: Constructive Lean 4 Universal 3D-Occupancy Grid Conservation proving forecasted occupied voxels `vOcc` plus free-space voxels `vFree` (`vOcc + vFree = vTot`) across `h` future horizons satisfy `h * vOcc + h * vFree = h * vTot` (`arXiv:2612.05243`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Ye Wu, Ruiqi Song, Nanxin Zeng, Junjie Cheng, Ximiao Li, Yunfeng Ai ([arXiv:2612.05243](https://arxiv.org/abs/2612.05243))
- **Contribution:** `contributions/2026-12-04_streamocc-4dgs-lean` (#5080)
- **Verification:** Python `0/0/0` (`b14e2c794bef310a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3D-Occupancy Grid Conservation proving forecasted occupied voxels `vOcc` plus free-space voxels `vFree` (`vOcc + vFree = vTot`) across `h` future horizons satisfy `h * vOcc + h * vFree = h * vTot` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (StreamOcc 4D-Gaussian Stream Occupancy Voxel-Grid Conservation) (`0/0/0`):** exact arithmetic audit (`b14e2c794bef310a`).
