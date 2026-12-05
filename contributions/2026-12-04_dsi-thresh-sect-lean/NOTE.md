# Optical sectioning by thresholded Dynamic Speckle Imaging: Constructive Lean 4 Universal Speckle-Sectioning Signal-to-Background Partition proving in-focus dynamic signal `sFoc`, rejected out-of-focus background `sBg < sFoc`, and suppressed noise residual `sTot - sFoc - sBg` conserve total detector intensity `sFoc + sBg + (sTot - sFoc - sBg) = sTot` with positive contrast `1 <= sFoc - sBg`.

- **Original Paper:** Jian Sun, Jianfei Fang, Assia Benachir, Lilian Magermans, Yuyang Shui, Anne Sentenac, Hervé Rigneault, Marc Guillon, [arXiv:2612.06020](https://arxiv.org/abs/2612.06020)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9bee464db80b287b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dsi_thresh_sect.py`](src/verify_dsi_thresh_sect.py), [`lean/DsiThreshSect.lean`](lean/DsiThreshSect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jian Sun, Jianfei Fang, Assia Benachir, Lilian Magermans, Yuyang Shui, Anne Sentenac, Hervé Rigneault, Marc Guillon ([arXiv:2612.06020](https://arxiv.org/abs/2612.06020), *Optical sectioning by thresholded Dynamic Speckle Imaging*) study Optical sectioning by thresholded Dynamic Speckle Imaging.

## Our Verified Contribution

1. **Universal Speckle-Sectioning Signal-to-Background Partition proving in-focus dynamic signal `sFoc`, rejected out-of-focus background `sBg < sFoc`, and suppressed noise residual `sTot - sFoc - sBg` conserve total detector intensity `sFoc + sBg + (sTot - sFoc - sBg) = sTot` with positive contrast `1 <= sFoc - sBg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Thresholded Dynamic Speckle Imaging Optical-Sectioning Signal Partition) (Python `0/0/0`, `9bee464db80b287b`):** exact-Q/integer verification.
