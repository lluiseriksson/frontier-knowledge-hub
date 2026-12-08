# Entropy Inequalities and Saturations (`arXiv:2612.11014`)

- **Cycle:** `#1922` | **Contrib:** `#18433` | **Sweep:** `#19929`
- **Opportunity ID:** `OPP-2026-12-08-19959`
- **Domain:** `Quantum Information & Entropy Inequalities (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_entropy_inequalities_saturations.py`](./verify_entropy_inequalities_saturations.py) — `CHECKS=191`, `OVERALL: ALL PASS`, `CERT_SHA256=01dec64e0559889fa0f2a0b67bfe2c6b6fb97fbe2261e24b57dac210f635556b`
- **Lean 4.36.0 Module:** [`lean/EntropyInequalitiesSaturations.lean`](./lean/EntropyInequalitiesSaturations.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes sharp folded-modulus continuity |eta(a)-eta(b)| <= eta(min(|a-b|, 1-|a-b|)), Lambert-W Holder bounds, subadditivity/Araki-Lieb saturations, and Pinsker KL gaps.

- Verified 191 exact-Q checks for folded modulus c <= 1/2, power prefactors (1-1/v)^v, and rational atanh-bracketed Klein and Pinsker inequalities
- Formalized 20 Init-only Lean 4.36.0 theorems proving foldedModulus_symmetry, absDiff triangle inequality, Araki-Lieb triangle closure, and Pinsker positivity (ALL_ZERO_BAD)
