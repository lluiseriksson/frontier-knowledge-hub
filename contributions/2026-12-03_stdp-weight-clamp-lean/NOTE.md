# How the shape of the STDP window lets one neuron learn repeating spike patterns: Constructive Lean 4 Universal hard-bounded STDP synaptic-weight theorem (`clip wmax (w + dw)`)

- **Original Paper:** Mohammad Danesh, Alireza Valizadeh, [arXiv:2612.04176](https://arxiv.org/abs/2612.04176)
- **Date (UTC):** 2026-12-03T22:41:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80980521aed42a36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stdp_weight_clamp.py`](src/verify_stdp_weight_clamp.py), [`lean/StdpWeightClamp.lean`](lean/StdpWeightClamp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohammad Danesh, Alireza Valizadeh ([arXiv:2612.04176](https://arxiv.org/abs/2612.04176), *How the shape of the STDP window lets one neuron learn repeating spike patterns*) study How the shape of the STDP window lets one neuron learn repeating spike patterns.

## Our Verified Contribution

1. **Universal hard-bounded STDP synaptic-weight theorem (`clip wmax (w + dw)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (STDP Learning of Repeating Spike Patterns: Bounded Synaptic-Weight Plasticity) (Python `0/0/0`, `80980521aed42a36`):** exact-Q/integer verification.
