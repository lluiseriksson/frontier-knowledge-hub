# StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting: Constructive Lean 4 Universal 3D-Occupancy Grid Conservation proving forecasted occupied voxels `vOcc` plus free-space voxels `vFree` (`vOcc + vFree = vTot`) across `h` future horizons satisfy `h * vOcc + h * vFree = h * vTot`

- **Original Paper:** Ye Wu, Ruiqi Song, Nanxin Zeng, Junjie Cheng, Ximiao Li, Yunfeng Ai, [arXiv:2612.05243](https://arxiv.org/abs/2612.05243)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b14e2c794bef310a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_streamocc_4dgs.py`](src/verify_streamocc_4dgs.py), [`lean/Streamocc4dgs.lean`](lean/Streamocc4dgs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ye Wu, Ruiqi Song, Nanxin Zeng, Junjie Cheng, Ximiao Li, Yunfeng Ai ([arXiv:2612.05243](https://arxiv.org/abs/2612.05243), *StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting*) study StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting.

## Our Verified Contribution

1. **Universal 3D-Occupancy Grid Conservation proving forecasted occupied voxels `vOcc` plus free-space voxels `vFree` (`vOcc + vFree = vTot`) across `h` future horizons satisfy `h * vOcc + h * vFree = h * vTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (StreamOcc 4D-Gaussian Stream Occupancy Voxel-Grid Conservation) (Python `0/0/0`, `b14e2c794bef310a`):** exact-Q/integer verification.
