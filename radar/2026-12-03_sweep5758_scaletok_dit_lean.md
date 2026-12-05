# Sweep #5758 — ScaleTok: How Should Latent Token Budgets Scale for Diffusion Transformers?: Constructive Lean 4 Universal DiT Self-Attention Quadratic Savings proving compressing latent token count `kLat < nBase` strictly slashes self-attention matrix size quadratically `kLat * kLat < nBase * nBase` (`arXiv:2612.06314`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Yusuf Dalva, Arpit Bansal, Ashwini Pokle, Peyman Milanfar, Mauricio Delbracio ([arXiv:2612.06314](https://arxiv.org/abs/2612.06314))
- **Contribution:** `contributions/2026-12-04_scaletok-dit-lean` (#5582)
- **Verification:** Python `0/0/0` (`0786b7b314b49309`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal DiT Self-Attention Quadratic Savings proving compressing latent token count `kLat < nBase` strictly slashes self-attention matrix size quadratically `kLat * kLat < nBase * nBase` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ScaleTok Diffusion-Transformer Quadratic Token-Budget Scaling Bound) (`0/0/0`):** exact arithmetic audit (`0786b7b314b49309`).
