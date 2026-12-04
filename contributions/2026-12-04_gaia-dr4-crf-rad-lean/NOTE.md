# Testing the Gaia DR3 and DR4 Celestial Reference Frame at Bright and Faint Magnitudes with Radio Astrometry: Constructive Lean 4 Universal CRF-Residual Improvement Bound proving positive astrometric precision gain `gain >= 1` with `eDr4 + gain = eDr3` enforces `eDr4 < eDr3`

- **Original Paper:** Qi Xu, Shilong Liao, Qiqi Wu, Ye Ding, Keyu Zhu, Shangyu Wen, Zhaoxiang Qi, [arXiv:2612.04723](https://arxiv.org/abs/2612.04723)
- **Date (UTC):** 2026-12-04T12:06:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ab15a563d39e5d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_crf_rad.py`](src/verify_gaia_dr4_crf_rad.py), [`lean/GaiaDr4CrfRad.lean`](lean/GaiaDr4CrfRad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qi Xu, Shilong Liao, Qiqi Wu, Ye Ding, Keyu Zhu, Shangyu Wen, Zhaoxiang Qi ([arXiv:2612.04723](https://arxiv.org/abs/2612.04723), *Testing the Gaia DR3 and DR4 Celestial Reference Frame at Bright and Faint Magnitudes with Radio Astrometry*) study Testing the Gaia DR3 and DR4 Celestial Reference Frame at Bright and Faint Magnitudes with Radio Astrometry.

## Our Verified Contribution

1. **Universal CRF-Residual Improvement Bound proving positive astrometric precision gain `gain >= 1` with `eDr4 + gain = eDr3` enforces `eDr4 < eDr3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 vs DR3 Radio-Astrometry Reference-Frame Precision Gain) (Python `0/0/0`, `7ab15a563d39e5d6`):** exact-Q/integer verification.
