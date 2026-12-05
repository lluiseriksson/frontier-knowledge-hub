# Data-taking strategy for dark-photon dark matter searches with FLASH and BabyIAXO: Constructive Lean 4 Universal Haloscope-Campaign Exposure Split proving partitioning `tot` search days between FLASH cavity scanning `fl` and BabyIAXO magnet exposure `1 <= bx` (`fl + bx = tot`) satisfies `fl < tot` and `tot - fl = bx`.

- **Original Paper:** Víctor Fonoll, Maurizio Giannotti, Giacomo Landini et al., [arXiv:2611.38175](https://arxiv.org/abs/2611.38175)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f2f1739d19f27f3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flash_babyiaxo.py`](src/verify_flash_babyiaxo.py), [`lean/FlashBabyiaxo.lean`](lean/FlashBabyiaxo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Víctor Fonoll, Maurizio Giannotti, Giacomo Landini et al. ([arXiv:2611.38175](https://arxiv.org/abs/2611.38175), *Data-taking strategy for dark-photon dark matter searches with FLASH and BabyIAXO*) study Data-taking strategy for dark-photon dark matter searches with FLASH and BabyIAXO.

## Our Verified Contribution

1. **Universal Haloscope-Campaign Exposure Split proving partitioning `tot` search days between FLASH cavity scanning `fl` and BabyIAXO magnet exposure `1 <= bx` (`fl + bx = tot`) satisfies `fl < tot` and `tot - fl = bx`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FLASH & BabyIAXO Dark-Photon Search Combined-Exposure Schedule Identity) (Python `0/0/0`, `3f2f1739d19f27f3`):** exact-Q/integer verification.
