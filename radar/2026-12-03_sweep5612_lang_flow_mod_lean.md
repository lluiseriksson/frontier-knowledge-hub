# Sweep #5612 — Towards Training Your Language Flow Model from Scratch: Constructive Lean 4 Universal Flow-ODE Step Reduction proving generating a length-`L` sequence in `kOde < L` parallel flow integration steps of cost `c >= 1` strictly beats token-by-token autoregressive decoding `kOde * c < L * c` (`arXiv:2612.06003`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Adnen Abdessaied, Ravichandra Addanki, Axel Sauer, Dustin Podell, Robin Rombach ([arXiv:2612.06003](https://arxiv.org/abs/2612.06003))
- **Contribution:** `contributions/2026-12-04_lang-flow-mod-lean` (#5448)
- **Verification:** Python `0/0/0` (`f9fce676a2aa46ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Flow-ODE Step Reduction proving generating a length-`L` sequence in `kOde < L` parallel flow integration steps of cost `c >= 1` strictly beats token-by-token autoregressive decoding `kOde * c < L * c` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Language Flow Model Fixed-Step ODE vs Autoregressive Decoding Cost Bound) (`0/0/0`):** exact arithmetic audit (`f9fce676a2aa46ae`).
