# ScaleTok: How Should Latent Token Budgets Scale for Diffusion Transformers?: Constructive Lean 4 Universal DiT Self-Attention Quadratic Savings proving compressing latent token count `kLat < nBase` strictly slashes self-attention matrix size quadratically `kLat * kLat < nBase * nBase`

- **Original Paper:** Yusuf Dalva, Arpit Bansal, Ashwini Pokle, Peyman Milanfar, Mauricio Delbracio, [arXiv:2612.06314](https://arxiv.org/abs/2612.06314)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0786b7b314b49309`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scaletok_dit.py`](src/verify_scaletok_dit.py), [`lean/ScaletokDit.lean`](lean/ScaletokDit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yusuf Dalva, Arpit Bansal, Ashwini Pokle, Peyman Milanfar, Mauricio Delbracio ([arXiv:2612.06314](https://arxiv.org/abs/2612.06314), *ScaleTok: How Should Latent Token Budgets Scale for Diffusion Transformers?*) study ScaleTok: How Should Latent Token Budgets Scale for Diffusion Transformers?.

## Our Verified Contribution

1. **Universal DiT Self-Attention Quadratic Savings proving compressing latent token count `kLat < nBase` strictly slashes self-attention matrix size quadratically `kLat * kLat < nBase * nBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ScaleTok Diffusion-Transformer Quadratic Token-Budget Scaling Bound) (Python `0/0/0`, `0786b7b314b49309`):** exact-Q/integer verification.
