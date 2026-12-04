# Sweep #4025 — AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling: Constructive Lean 4 Universal occupancy-state conservation proving resolving `d <= nUnk` unknown aerial voxels into newly observed occupied voxels preserves total 4D voxel count (`(nOcc + d) + nFree + (nUnk - d) = nOcc + nFree + nUnk`) (`arXiv:2612.01672`)

- **Date (UTC):** 2026-12-04T09:44:58Z
- **Original author(s):** Jianqiang Xiao, Zhengyang Han, Xiang Deng, Zhekai Zhang, Changfeng Sun, Liqiang Nie ([arXiv:2612.01672](https://arxiv.org/abs/2612.01672))
- **Contribution:** `contributions/2026-12-04_aeroocc-4d-grid-lean` (#3925)
- **Verification:** Python `0/0/0` (`69bdf4276f1c9ed1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal occupancy-state conservation proving resolving `d <= nUnk` unknown aerial voxels into newly observed occupied voxels preserves total 4D voxel count (`(nOcc + d) + nFree + (nUnk - d) = nOcc + nFree + nUnk`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AeroOcc 4D Aerial-Occupancy Tri-State Voxel Conservation) (`0/0/0`):** exact arithmetic audit (`69bdf4276f1c9ed1`).
