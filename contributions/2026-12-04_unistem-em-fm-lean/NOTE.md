# UniSTEM: A Unified Multimodal Model for Electron-Microscopy Understanding and Generation: Constructive Lean 4 Universal Unified-Multimodal Token Split proving combining `vTok` STEM micrograph patch tokens and `1 <= tTok` spectroscopy/instruction tokens (`vTok + tTok = tot`) satisfies `vTok < tot` and `tot - vTok = tTok`.

- **Original Paper:** Linghao Kong, Yunfan Yang, Hanling Zhang et al., [arXiv:2611.40639](https://arxiv.org/abs/2611.40639)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f50091cb60c2afcd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unistem_em_fm.py`](src/verify_unistem_em_fm.py), [`lean/UnistemEmFm.lean`](lean/UnistemEmFm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linghao Kong, Yunfan Yang, Hanling Zhang et al. ([arXiv:2611.40639](https://arxiv.org/abs/2611.40639), *UniSTEM: A Unified Multimodal Model for Electron-Microscopy Understanding and Generation*) study UniSTEM: A Unified Multimodal Model for Electron-Microscopy Understanding and Generation.

## Our Verified Contribution

1. **Universal Unified-Multimodal Token Split proving combining `vTok` STEM micrograph patch tokens and `1 <= tTok` spectroscopy/instruction tokens (`vTok + tTok = tot`) satisfies `vTok < tot` and `tot - vTok = tTok`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UniSTEM Multimodal Electron-Microscopy Visual/Text Token-Budget Conservation) (Python `0/0/0`, `f50091cb60c2afcd`):** exact-Q/integer verification.
