# Towards Training Your Language Flow Model from Scratch: Constructive Lean 4 Universal Flow-ODE Step Reduction proving generating a length-`L` sequence in `kOde < L` parallel flow integration steps of cost `c >= 1` strictly beats token-by-token autoregressive decoding `kOde * c < L * c`

- **Original Paper:** Adnen Abdessaied, Ravichandra Addanki, Axel Sauer, Dustin Podell, Robin Rombach, [arXiv:2612.06003](https://arxiv.org/abs/2612.06003)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f9fce676a2aa46ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lang_flow_mod.py`](src/verify_lang_flow_mod.py), [`lean/LangFlowMod.lean`](lean/LangFlowMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adnen Abdessaied, Ravichandra Addanki, Axel Sauer, Dustin Podell, Robin Rombach ([arXiv:2612.06003](https://arxiv.org/abs/2612.06003), *Towards Training Your Language Flow Model from Scratch*) study Towards Training Your Language Flow Model from Scratch.

## Our Verified Contribution

1. **Universal Flow-ODE Step Reduction proving generating a length-`L` sequence in `kOde < L` parallel flow integration steps of cost `c >= 1` strictly beats token-by-token autoregressive decoding `kOde * c < L * c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Language Flow Model Fixed-Step ODE vs Autoregressive Decoding Cost Bound) (Python `0/0/0`, `f9fce676a2aa46ae`):** exact-Q/integer verification.
