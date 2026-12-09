# Integrability of formal vector fields (`arXiv:2612.10088`)

- **Cycle:** `#2703` | **Contrib:** `#22308` | **Sweep:** `#24714`
- **Opportunity ID:** `OPP-2026-12-09-24619`
- **Domain:** `Algebraic Geometry, Formal Vector Fields & Modular First Integrals (math.AG)`
- **Python Verifier (`-W error`):** [`verify_formal_vector_field_integrals.py`](./verify_formal_vector_field_integrals.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5d8fab13c62ff565c66585af747e438885b72fd7be094a5a4b4086ebbbe49267`
- **Lean 4.36.0 Module:** [`lean/FormalVectorFieldIntegrals.lean`](./lean/FormalVectorFieldIntegrals.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies characteristic-p resonance first integrals (a*s + b*t = 0 mod p), exact Darboux cofactor cancellation, and derivation Leibniz law.

- Verified 3 exact-integer bivariate polynomial derivation suites over Z and F_p confirming Darboux cofactors and modular first integrals
- Formalized 20 Init-only Lean 4.36.0 theorems including resonance_mod_p_zero, darboux_cofactor_cancellation, and char_p_frobenius_power_weight (ALL_ZERO_BAD)
