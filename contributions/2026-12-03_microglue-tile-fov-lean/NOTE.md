# MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs: Constructive Lean 4 Universal tile-stitching FOV expansion proving stitching two micrographs of widths `w1, w2` with strict partial overlap `ov < w2` strictly widens field-of-view `w1 < w1 + w2 - ov` by exact net width `w2 - ov`

- **Original Paper:** Zhiming Wu, Boyuan Ma, [arXiv:2612.03910](https://arxiv.org/abs/2612.03910)
- **Date (UTC):** 2026-12-04T04:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e77d124dae1845f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_microglue_tile_fov.py`](src/verify_microglue_tile_fov.py), [`lean/MicroglueTileFov.lean`](lean/MicroglueTileFov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiming Wu, Boyuan Ma ([arXiv:2612.03910](https://arxiv.org/abs/2612.03910), *MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs*) study MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs.

## Our Verified Contribution

1. **Universal tile-stitching FOV expansion proving stitching two micrographs of widths `w1, w2` with strict partial overlap `ov < w2` strictly widens field-of-view `w1 < w1 + w2 - ov` by exact net width `w2 - ov` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MicroGlue Two-Tile Materials Micrograph Stitching Field-of-View Expansion) (Python `0/0/0`, `e77d124dae1845f1`):** exact-Q/integer verification.
