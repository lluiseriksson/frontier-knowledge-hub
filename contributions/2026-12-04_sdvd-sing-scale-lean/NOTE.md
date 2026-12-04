# SDVD Fine-Tuning with One Trainable Scale per Singular Value: Constructive Lean 4 Universal SDVD-vs-LoRA Parameter Dominance proving `r >= 1` singular-value scales strictly beat rank-`r` LoRA adapter cost `r * (2 * d)` whenever `d >= 1`

- **Original Paper:** Zijiang Yang, [arXiv:2612.00071](https://arxiv.org/abs/2612.00071)
- **Date (UTC):** 2026-12-04T12:06:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ec5c9c4786de366`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sdvd_sing_scale.py`](src/verify_sdvd_sing_scale.py), [`lean/SdvdSingScale.lean`](lean/SdvdSingScale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zijiang Yang ([arXiv:2612.00071](https://arxiv.org/abs/2612.00071), *SDVD Fine-Tuning with One Trainable Scale per Singular Value*) study SDVD Fine-Tuning with One Trainable Scale per Singular Value.

## Our Verified Contribution

1. **Universal SDVD-vs-LoRA Parameter Dominance proving `r >= 1` singular-value scales strictly beat rank-`r` LoRA adapter cost `r * (2 * d)` whenever `d >= 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SDVD Singular-Value Scale Parameter Compression vs LoRA) (Python `0/0/0`, `7ec5c9c4786de366`):** exact-Q/integer verification.
