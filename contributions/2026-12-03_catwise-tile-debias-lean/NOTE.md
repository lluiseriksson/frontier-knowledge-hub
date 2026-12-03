# Gaia DR3-based Astrometric Recalibration of CatWISE2020. I. Tile-level Positional Corrections: Constructive Lean 4 Universal astrometric tile-offset debiasing theorem

- **Original Paper:** Keyu Zhu, Shilong Liao, Zhenghong Tang, Yanzhen Hao, Ye Ding, Qiqi Wu, [arXiv:2612.03545](https://arxiv.org/abs/2612.03545)
- **Date (UTC):** 2026-12-03T22:41:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`993f6ec10c7de418`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_catwise_tile_debias.py`](src/verify_catwise_tile_debias.py), [`lean/CatwiseTileDebias.lean`](lean/CatwiseTileDebias.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keyu Zhu, Shilong Liao, Zhenghong Tang, Yanzhen Hao, Ye Ding, Qiqi Wu ([arXiv:2612.03545](https://arxiv.org/abs/2612.03545), *Gaia DR3-based Astrometric Recalibration of CatWISE2020. I. Tile-level Positional Corrections*) study Gaia DR3-based Astrometric Recalibration of CatWISE2020. I. Tile-level Positional Corrections.

## Our Verified Contribution

1. **Universal astrometric tile-offset debiasing theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR3 Recalibration of `CatWISE2020`: Exact Tile-Bias Residual Elimination) (Python `0/0/0`, `993f6ec10c7de418`):** exact-Q/integer verification.
