# Confidence Calibration Across Tiling Configurations in Sliced Object Detection: Constructive Lean 4 Universal tiling-grid cardinality law proving refining both row and column slice counts (`r1 < r2`, `c1 <= c2`, `1 <= c2`) strictly increases sliced detector tiles (`r1 * c1 < r2 * c2`)

- **Original Paper:** Shengwei Zhang, Shenkang Qian, Haoda Dai, Yuheng Song, Boming Zhang, [arXiv:2612.01706](https://arxiv.org/abs/2612.01706)
- **Date (UTC):** 2026-12-04T09:44:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`93b8fea79ee08cd7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sliced_tile_calib.py`](src/verify_sliced_tile_calib.py), [`lean/SlicedTileCalib.lean`](lean/SlicedTileCalib.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shengwei Zhang, Shenkang Qian, Haoda Dai, Yuheng Song, Boming Zhang ([arXiv:2612.01706](https://arxiv.org/abs/2612.01706), *Confidence Calibration Across Tiling Configurations in Sliced Object Detection*) study Confidence Calibration Across Tiling Configurations in Sliced Object Detection.

## Our Verified Contribution

1. **Universal tiling-grid cardinality law proving refining both row and column slice counts (`r1 < r2`, `c1 <= c2`, `1 <= c2`) strictly increases sliced detector tiles (`r1 * c1 < r2 * c2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sliced Object Detection Tiling-Grid Monotonicity) (Python `0/0/0`, `93b8fea79ee08cd7`):** exact-Q/integer verification.
