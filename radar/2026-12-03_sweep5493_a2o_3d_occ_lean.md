# Sweep #5493 — A2O: Asset-to-Occupancy for Vision-Only Semantic 3D Occupancy Auto-Labeling: Constructive Lean 4 Universal 3D Voxel-Occupancy Partition proving occupied voxels `occ <= nx * ny * nz` satisfy exact free-space recovery `occ + (nx * ny * nz - occ) = nx * ny * nz` and positive grid volume whenever `nx, ny, nz >= 1` (`arXiv:2612.05727`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Konyul Park, Daehun Kim, Joonwon Choi, Jun Won Choi ([arXiv:2612.05727](https://arxiv.org/abs/2612.05727))
- **Contribution:** `contributions/2026-12-04_a2o-3d-occ-lean` (#5329)
- **Verification:** Python `0/0/0` (`e57f8dba32e106bc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3D Voxel-Occupancy Partition proving occupied voxels `occ <= nx * ny * nz` satisfy exact free-space recovery `occ + (nx * ny * nz - occ) = nx * ny * nz` and positive grid volume whenever `nx, ny, nz >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (A2O Semantic 3D Voxel-Occupancy Grid Partition Conservation) (`0/0/0`):** exact arithmetic audit (`e57f8dba32e106bc`).
