# Horus: A Foundation Model for MRI at Any Grain and Any Scale: Constructive Lean 4 Universal 3D Voxel-to-Patch Compression proving doubling MRI grid resolution from `1 <= nTok` patch tokens per axis to `2 * nTok` voxels multiplies 3D volume by exact factor `8` (`(2 * nTok)^3 = 8 * nTok^3`) with strict compression `nTok^3 < (2 * nTok)^3`.

- **Original Paper:** Francesco Correnti, Vincenzo Yuto Civale, Andrew D. Bagdanov, Alberto Magi, Pietro Pala, Niccolò Biondi, [arXiv:2612.04594](https://arxiv.org/abs/2612.04594)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2efcc690ab18d806`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_horus_mri_fm.py`](src/verify_horus_mri_fm.py), [`lean/HorusMriFm.lean`](lean/HorusMriFm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Correnti, Vincenzo Yuto Civale, Andrew D. Bagdanov, Alberto Magi, Pietro Pala, Niccolò Biondi ([arXiv:2612.04594](https://arxiv.org/abs/2612.04594), *Horus: A Foundation Model for MRI at Any Grain and Any Scale*) study Horus: A Foundation Model for MRI at Any Grain and Any Scale.

## Our Verified Contribution

1. **Universal 3D Voxel-to-Patch Compression proving doubling MRI grid resolution from `1 <= nTok` patch tokens per axis to `2 * nTok` voxels multiplies 3D volume by exact factor `8` (`(2 * nTok)^3 = 8 * nTok^3`) with strict compression `nTok^3 < (2 * nTok)^3`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Horus Multi-Scale 3D MRI Patch-Token Cubic Reduction Identity) (Python `0/0/0`, `2efcc690ab18d806`):** exact-Q/integer verification.
