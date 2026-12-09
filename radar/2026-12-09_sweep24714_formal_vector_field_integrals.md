# Sweep #24714 — Integrability of formal vector fields (`arXiv:2612.10088`, Cycle #2703)

- **Date:** 2026-12-09
- **Paper:** *Integrability of formal vector fields*, `arXiv:2612.10088` (`Algebraic Geometry, Formal Vector Fields & Modular First Integrals (math.AG)`)
- **Contribution:** [#22308 — `contributions/2026-12-09_formal_vector_field_integrals/NOTE.md`](../contributions/2026-12-09_formal_vector_field_integrals/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24619` | **Verifier SHA-256:** `5d8fab13c62ff565c66585af747e438885b72fd7be094a5a4b4086ebbbe49267`
- **Verification:** **CLEAN PASS** — `python -W error verify_formal_vector_field_integrals.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FormalVectorFieldIntegrals.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer bivariate polynomial derivation suites over Z and F_p confirming Darboux cofactors and modular first integrals
- Formalized 20 Init-only Lean 4.36.0 theorems including resonance_mod_p_zero, darboux_cofactor_cancellation, and char_p_frobenius_power_weight (ALL_ZERO_BAD)
