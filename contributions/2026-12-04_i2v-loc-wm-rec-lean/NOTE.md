# Leave Traces Wherever It Goes: Localized Watermark Recovery for Image-to-Video Generation: Constructive Lean 4 Universal Video-Watermark Recovery Conservation proving generated I2V frames `nTot` split into localized watermark-recovered frames `nRec` and occluded/lost frames `nLost` (`nRec + nLost = nTot`) satisfy `nRec <= nTot ∧ nTot - nRec = nLost`

- **Original Paper:** Yu-Feng Chen, Wei-Han Chen, Chun-Shien Lu, Jun-Cheng Chen, [arXiv:2612.05475](https://arxiv.org/abs/2612.05475)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0dd3329e041d233f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_i2v_loc_wm_rec.py`](src/verify_i2v_loc_wm_rec.py), [`lean/I2vLocWmRec.lean`](lean/I2vLocWmRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu-Feng Chen, Wei-Han Chen, Chun-Shien Lu, Jun-Cheng Chen ([arXiv:2612.05475](https://arxiv.org/abs/2612.05475), *Leave Traces Wherever It Goes: Localized Watermark Recovery for Image-to-Video Generation*) study Leave Traces Wherever It Goes: Localized Watermark Recovery for Image-to-Video Generation.

## Our Verified Contribution

1. **Universal Video-Watermark Recovery Conservation proving generated I2V frames `nTot` split into localized watermark-recovered frames `nRec` and occluded/lost frames `nLost` (`nRec + nLost = nTot`) satisfy `nRec <= nTot ∧ nTot - nRec = nLost` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Image-to-Video Localized Watermark Frame-Recovery Persistence Conservation) (Python `0/0/0`, `0dd3329e041d233f`):** exact-Q/integer verification.
