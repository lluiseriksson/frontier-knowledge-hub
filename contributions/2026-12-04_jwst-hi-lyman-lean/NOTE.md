# Excess Broadband Lyman-Series Opacity in Deep JWST/NIRCam Imaging: Constraints on Galaxy-associated HI Absorption: Constructive Lean 4 Universal Excess-Opacity Partition proving adding galaxy-associated damped HI optical depth `1 <= tGal` to mean IGM Lyman-series opacity `tIgm` (`tIgm + tGal = tTot`) strictly elevates total opacity `tIgm < tTot` with `tTot - tIgm = tGal`.

- **Original Paper:** Yongda Zhu, Eiichi Egami, Marcia J. Rieke et al., [arXiv:2611.37790](https://arxiv.org/abs/2611.37790)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c0d489f4d5285ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jwst_hi_lyman.py`](src/verify_jwst_hi_lyman.py), [`lean/JwstHiLyman.lean`](lean/JwstHiLyman.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongda Zhu, Eiichi Egami, Marcia J. Rieke et al. ([arXiv:2611.37790](https://arxiv.org/abs/2611.37790), *Excess Broadband Lyman-Series Opacity in Deep JWST/NIRCam Imaging: Constraints on Galaxy-associated HI Absorption*) study Excess Broadband Lyman-Series Opacity in Deep JWST/NIRCam Imaging: Constraints on Galaxy-associated HI Absorption.

## Our Verified Contribution

1. **Universal Excess-Opacity Partition proving adding galaxy-associated damped HI optical depth `1 <= tGal` to mean IGM Lyman-series opacity `tIgm` (`tIgm + tGal = tTot`) strictly elevates total opacity `tIgm < tTot` with `tTot - tIgm = tGal`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JWST/NIRCam Broadband Lyman-Series IGM-Plus-Galaxy-HI Opacity Sum) (Python `0/0/0`, `7c0d489f4d5285ff`):** exact-Q/integer verification.
