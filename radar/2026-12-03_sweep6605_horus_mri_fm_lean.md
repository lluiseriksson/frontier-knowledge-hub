# Sweep #6605 — Horus: A Foundation Model for MRI at Any Grain and Any Scale: Constructive Lean 4 Universal 3D Voxel-to-Patch Compression proving doubling MRI grid resolution from `1 <= nTok` patch tokens per axis to `2 * nTok` voxels multiplies 3D volume by exact factor `8` (`(2 * nTok)^3 = 8 * nTok^3`) with strict compression `nTok^3 < (2 * nTok)^3`. (`arXiv:2612.04594`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Francesco Correnti, Vincenzo Yuto Civale, Andrew D. Bagdanov, Alberto Magi, Pietro Pala, Niccolò Biondi ([arXiv:2612.04594](https://arxiv.org/abs/2612.04594))
- **Contribution:** `contributions/2026-12-04_horus-mri-fm-lean` (#6344)
- **Verification:** Python `0/0/0` (`2efcc690ab18d806`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3D Voxel-to-Patch Compression proving doubling MRI grid resolution from `1 <= nTok` patch tokens per axis to `2 * nTok` voxels multiplies 3D volume by exact factor `8` (`(2 * nTok)^3 = 8 * nTok^3`) with strict compression `nTok^3 < (2 * nTok)^3`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Horus Multi-Scale 3D MRI Patch-Token Cubic Reduction Identity) (`0/0/0`):** exact arithmetic audit (`2efcc690ab18d806`).
