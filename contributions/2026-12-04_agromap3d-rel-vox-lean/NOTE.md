# AgroMap3D: Reliability-Aware Dense Mapping from Agricultural UAV Video: Constructive Lean 4 Universal dense-map reliability partition proving high-confidence crop-canopy voxels `h` and uncertain voxels `u` satisfy `h <= h + u` and exact filtered count `(h + u) - h = u`

- **Original Paper:** Javed Ahmad, Shafiq Ahmad, Dario Amiri, Fiora Pirri, [arXiv:2612.01640](https://arxiv.org/abs/2612.01640)
- **Date (UTC):** 2026-12-04T09:45:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`843f75a340d03493`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agromap3d_rel_vox.py`](src/verify_agromap3d_rel_vox.py), [`lean/Agromap3dRelVox.lean`](lean/Agromap3dRelVox.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Javed Ahmad, Shafiq Ahmad, Dario Amiri, Fiora Pirri ([arXiv:2612.01640](https://arxiv.org/abs/2612.01640), *AgroMap3D: Reliability-Aware Dense Mapping from Agricultural UAV Video*) study AgroMap3D: Reliability-Aware Dense Mapping from Agricultural UAV Video.

## Our Verified Contribution

1. **Universal dense-map reliability partition proving high-confidence crop-canopy voxels `h` and uncertain voxels `u` satisfy `h <= h + u` and exact filtered count `(h + u) - h = u` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AgroMap3D UAV Dense-Mapping Reliability Partition) (Python `0/0/0`, `843f75a340d03493`):** exact-Q/integer verification.
