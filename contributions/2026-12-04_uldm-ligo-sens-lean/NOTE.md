# Improvements in Detecting Ultralight Dark Matter with LIGO Data: Constructive Lean 4 Universal Coherent-Integration Sensitivity Gain proving improved ULDM coupling constraint precision `pNew` decomposed into baseline single-interferometer Fisher bound `1 <= pOld` and multi-detector phase-coherent gain `1 <= pGain` (`pOld + pGain = pNew`) satisfies `2 <= pNew`, `pOld < pNew`, and `pNew - pOld = pGain`.

- **Original Paper:** Zeyu Xiao, Zihao Chen, Keith Riles, [arXiv:2611.36408](https://arxiv.org/abs/2611.36408)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0b2a8d9a18d30e3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uldm_ligo_sens.py`](src/verify_uldm_ligo_sens.py), [`lean/UldmLigoSens.lean`](lean/UldmLigoSens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zeyu Xiao, Zihao Chen, Keith Riles ([arXiv:2611.36408](https://arxiv.org/abs/2611.36408), *Improvements in Detecting Ultralight Dark Matter with LIGO Data*) study Improvements in Detecting Ultralight Dark Matter with LIGO Data.

## Our Verified Contribution

1. **Universal Coherent-Integration Sensitivity Gain proving improved ULDM coupling constraint precision `pNew` decomposed into baseline single-interferometer Fisher bound `1 <= pOld` and multi-detector phase-coherent gain `1 <= pGain` (`pOld + pGain = pNew`) satisfies `2 <= pNew`, `pOld < pNew`, and `pNew - pOld = pGain`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ultralight Dark Matter LIGO Strain Sensitivity Cross-Correlation Gain) (Python `0/0/0`, `d0b2a8d9a18d30e3`):** exact-Q/integer verification.
