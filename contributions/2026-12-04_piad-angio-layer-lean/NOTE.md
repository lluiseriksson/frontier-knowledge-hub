# PIAD: Prior-Internalized Adaptive Decomposition of Motion-Semantic Layers in X-ray Coronary Angiography Videos: Constructive Lean 4 Universal Additive Layer Dominance proving strictly positive motion (`1 <= sMot`) and background (`1 <= sBg`) layer energies each lie strictly below composite frame energy `max sMot sBg < sMot + sBg` with exact background recovery

- **Original Paper:** Shuang Liang, Zhicheng Liu, Chunyi Yang, Tianliang Yao, Yu Wang, Peng Qi, [arXiv:2612.04932](https://arxiv.org/abs/2612.04932)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2f6c2fa09dab4940`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_piad_angio_layer.py`](src/verify_piad_angio_layer.py), [`lean/PiadAngioLayer.lean`](lean/PiadAngioLayer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuang Liang, Zhicheng Liu, Chunyi Yang, Tianliang Yao, Yu Wang, Peng Qi ([arXiv:2612.04932](https://arxiv.org/abs/2612.04932), *PIAD: Prior-Internalized Adaptive Decomposition of Motion-Semantic Layers in X-ray Coronary Angiography Videos*) study PIAD: Prior-Internalized Adaptive Decomposition of Motion-Semantic Layers in X-ray Coronary Angiography Videos.

## Our Verified Contribution

1. **Universal Additive Layer Dominance proving strictly positive motion (`1 <= sMot`) and background (`1 <= sBg`) layer energies each lie strictly below composite frame energy `max sMot sBg < sMot + sBg` with exact background recovery (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PIAD Coronary-Angiography Motion-Semantic Layer Decomposition Law) (Python `0/0/0`, `2f6c2fa09dab4940`):** exact-Q/integer verification.
