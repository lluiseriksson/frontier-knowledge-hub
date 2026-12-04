# Spectral Control for LatentMoE: Constructive Lean 4 Universal two-layer spectral-control bound proving capping router and expert spectral norms (`s1 <= b1` and `s2 <= b2`) bounds their composed Lipschitz constant (`s1 * s2 <= b1 * b2`)

- **Original Paper:** Danyal Ahmed, John Zarka, Paul Janson, Eugene Belilovsky, Edouard Oyallon, [arXiv:2612.01316](https://arxiv.org/abs/2612.01316)
- **Date (UTC):** 2026-12-04T09:45:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8e2494110c8efea5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_latentmoe_spec_bnd.py`](src/verify_latentmoe_spec_bnd.py), [`lean/LatentmoeSpecBnd.lean`](lean/LatentmoeSpecBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Danyal Ahmed, John Zarka, Paul Janson, Eugene Belilovsky, Edouard Oyallon ([arXiv:2612.01316](https://arxiv.org/abs/2612.01316), *Spectral Control for LatentMoE*) study Spectral Control for LatentMoE.

## Our Verified Contribution

1. **Universal two-layer spectral-control bound proving capping router and expert spectral norms (`s1 <= b1` and `s2 <= b2`) bounds their composed Lipschitz constant (`s1 * s2 <= b1 * b2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LatentMoE Sub-Multiplicative Spectral-Norm Envelope) (Python `0/0/0`, `8e2494110c8efea5`):** exact-Q/integer verification.
