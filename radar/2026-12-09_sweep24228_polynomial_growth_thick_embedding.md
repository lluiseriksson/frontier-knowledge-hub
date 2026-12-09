# Sweep #24228 — Thick embeddings in polynomial growth groups and symmetric spaces (`arXiv:2612.10189`, Cycle #2662)

- **Date:** 2026-12-09
- **Paper:** *Thick embeddings in polynomial growth groups and symmetric spaces*, `arXiv:2612.10189` (`Group Theory, Polynomial-Growth Nilpotent Groups (math.GR)`)
- **Contribution:** [#21897 — `contributions/2026-12-09_polynomial_growth_thick_embedding/NOTE.md`](../contributions/2026-12-09_polynomial_growth_thick_embedding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24133` | **Verifier SHA-256:** `7cbfa56ff79953265e1f9d331f396063f4cf2cb6439929a27cef1c5f5fef4557`
- **Verification:** **CLEAN PASS** — `python -W error verify_polynomial_growth_thick_embedding.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PolynomialGrowthThickEmbedding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bass-Guivarc'h degree bounds (R^3: 3, H_3: 4, FreeNilp(2,3): 10), Haar volume sandwich, and exact Heisenberg group inverse laws
- Formalized 20 Init-only Lean 4.36.0 theorems including growth_exp_ratio_le_three_halves, heisenberg_right_inv, and heisenberg_commutator_z (ALL_ZERO_BAD)
