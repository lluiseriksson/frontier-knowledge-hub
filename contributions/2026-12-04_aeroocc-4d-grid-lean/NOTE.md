# AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling: Constructive Lean 4 Universal occupancy-state conservation proving resolving `d <= nUnk` unknown aerial voxels into newly observed occupied voxels preserves total 4D voxel count (`(nOcc + d) + nFree + (nUnk - d) = nOcc + nFree + nUnk`)

- **Original Paper:** Jianqiang Xiao, Zhengyang Han, Xiang Deng, Zhekai Zhang, Changfeng Sun, Liqiang Nie, [arXiv:2612.01672](https://arxiv.org/abs/2612.01672)
- **Date (UTC):** 2026-12-04T09:44:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`69bdf4276f1c9ed1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aeroocc_4d_grid.py`](src/verify_aeroocc_4d_grid.py), [`lean/Aeroocc4dGrid.lean`](lean/Aeroocc4dGrid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianqiang Xiao, Zhengyang Han, Xiang Deng, Zhekai Zhang, Changfeng Sun, Liqiang Nie ([arXiv:2612.01672](https://arxiv.org/abs/2612.01672), *AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling*) study AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling.

## Our Verified Contribution

1. **Universal occupancy-state conservation proving resolving `d <= nUnk` unknown aerial voxels into newly observed occupied voxels preserves total 4D voxel count (`(nOcc + d) + nFree + (nUnk - d) = nOcc + nFree + nUnk`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AeroOcc 4D Aerial-Occupancy Tri-State Voxel Conservation) (Python `0/0/0`, `69bdf4276f1c9ed1`):** exact-Q/integer verification.
