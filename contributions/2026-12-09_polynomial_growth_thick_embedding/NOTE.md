# Thick embeddings in polynomial growth groups and symmetric spaces (`arXiv:2612.10189`)

- **Cycle:** `#2662` | **Contrib:** `#21897` | **Sweep:** `#24228`
- **Opportunity ID:** `OPP-2026-12-09-24133`
- **Domain:** `Group Theory, Polynomial-Growth Nilpotent Groups (math.GR)`
- **Python Verifier (`-W error`):** [`verify_polynomial_growth_thick_embedding.py`](./verify_polynomial_growth_thick_embedding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7cbfa56ff79953265e1f9d331f396063f4cf2cb6439929a27cef1c5f5fef4557`
- **Lean 4.36.0 Module:** [`lean/PolynomialGrowthThickEmbedding.lean`](./lean/PolynomialGrowthThickEmbedding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bass-Guivarc'h degree p >= 3 ratio 1 < p/(p-1) <= 3/2, thick volume sandwich 1 <= 2*D_H, and Heisenberg unitriangular commutator law.

- Verified 3 exact-Q Bass-Guivarc'h degree bounds (R^3: 3, H_3: 4, FreeNilp(2,3): 10), Haar volume sandwich, and exact Heisenberg group inverse laws
- Formalized 20 Init-only Lean 4.36.0 theorems including growth_exp_ratio_le_three_halves, heisenberg_right_inv, and heisenberg_commutator_z (ALL_ZERO_BAD)
