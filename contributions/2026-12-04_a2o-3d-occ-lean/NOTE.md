# A2O: Asset-to-Occupancy for Vision-Only Semantic 3D Occupancy Auto-Labeling: Constructive Lean 4 Universal 3D Voxel-Occupancy Partition proving occupied voxels `occ <= nx * ny * nz` satisfy exact free-space recovery `occ + (nx * ny * nz - occ) = nx * ny * nz` and positive grid volume whenever `nx, ny, nz >= 1`

- **Original Paper:** Konyul Park, Daehun Kim, Joonwon Choi, Jun Won Choi, [arXiv:2612.05727](https://arxiv.org/abs/2612.05727)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e57f8dba32e106bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_a2o_3d_occ.py`](src/verify_a2o_3d_occ.py), [`lean/A2o3dOcc.lean`](lean/A2o3dOcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Konyul Park, Daehun Kim, Joonwon Choi, Jun Won Choi ([arXiv:2612.05727](https://arxiv.org/abs/2612.05727), *A2O: Asset-to-Occupancy for Vision-Only Semantic 3D Occupancy Auto-Labeling*) study A2O: Asset-to-Occupancy for Vision-Only Semantic 3D Occupancy Auto-Labeling.

## Our Verified Contribution

1. **Universal 3D Voxel-Occupancy Partition proving occupied voxels `occ <= nx * ny * nz` satisfy exact free-space recovery `occ + (nx * ny * nz - occ) = nx * ny * nz` and positive grid volume whenever `nx, ny, nz >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (A2O Semantic 3D Voxel-Occupancy Grid Partition Conservation) (Python `0/0/0`, `e57f8dba32e106bc`):** exact-Q/integer verification.
