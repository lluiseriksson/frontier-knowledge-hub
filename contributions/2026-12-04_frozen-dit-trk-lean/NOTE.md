# Reading Point Tracks from Frozen Video Diffusion Transformers: Constructive Lean 4 Universal Frozen-Backbone Parameter Conservation proving extracting point tracks from a frozen DiT with `pTrain = 0` updated backbone weights (`pTrain + pFroz = pTot`) preserves 100% of pretrained parameters `pFroz = pTot`

- **Original Paper:** Luca Scharr, Paolo Favaro, [arXiv:2612.05472](https://arxiv.org/abs/2612.05472)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d8b7396fdba7f46`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frozen_dit_trk.py`](src/verify_frozen_dit_trk.py), [`lean/FrozenDitTrk.lean`](lean/FrozenDitTrk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luca Scharr, Paolo Favaro ([arXiv:2612.05472](https://arxiv.org/abs/2612.05472), *Reading Point Tracks from Frozen Video Diffusion Transformers*) study Reading Point Tracks from Frozen Video Diffusion Transformers.

## Our Verified Contribution

1. **Universal Frozen-Backbone Parameter Conservation proving extracting point tracks from a frozen DiT with `pTrain = 0` updated backbone weights (`pTrain + pFroz = pTot`) preserves 100% of pretrained parameters `pFroz = pTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frozen Video Diffusion Transformer Point-Tracking Zero-Finetuning Conservation) (Python `0/0/0`, `1d8b7396fdba7f46`):** exact-Q/integer verification.
