# Quantifying the thermal resonance contribution to the low-pT pion yield in heavy-ion collisions at the LHC: Constructive Lean 4 Universal resonance feed-down monotonicity proving total pion yield strictly exceeds primary thermal yield (`yPrim < yPrim + yRes`) and feed-down fraction `yRes / (yPrim + yRes)` increases monotonically with `yRes`

- **Original Paper:** Tim Weinreich, Rossana Facen, Federica Capellino, Andrea Dubla, Silvia Masciocchi, Ilya Selyuzhenkov, [arXiv:2612.04065](https://arxiv.org/abs/2612.04065)
- **Date (UTC):** 2026-12-04T02:34:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7d1133286f2e4ad5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lhc_pion_resonance.py`](src/verify_lhc_pion_resonance.py), [`lean/LhcPionResonance.lean`](lean/LhcPionResonance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tim Weinreich, Rossana Facen, Federica Capellino, Andrea Dubla, Silvia Masciocchi, Ilya Selyuzhenkov ([arXiv:2612.04065](https://arxiv.org/abs/2612.04065), *Quantifying the thermal resonance contribution to the low-pT pion yield in heavy-ion collisions at the LHC*) study Quantifying the thermal resonance contribution to the low-pT pion yield in heavy-ion collisions at the LHC.

## Our Verified Contribution

1. **Universal resonance feed-down monotonicity proving total pion yield strictly exceeds primary thermal yield (`yPrim < yPrim + yRes`) and feed-down fraction `yRes / (yPrim + yRes)` increases monotonically with `yRes` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LHC Low-pT Pion Yield Resonance Feed-Down Monotonicity) (Python `0/0/0`, `7d1133286f2e4ad5`):** exact-Q/integer verification.
