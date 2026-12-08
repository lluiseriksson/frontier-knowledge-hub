# Measurement Schemes for Interacting Quantum Fields (`arXiv:2612.11197`)

- **Cycle:** `#1939` | **Contrib:** `#18450` | **Sweep:** `#19946`
- **Opportunity ID:** `OPP-2026-12-08-19976`
- **Domain:** `Algebraic Quantum Field Theory (math-ph)`
- **Python Verifier (`-W error`):** [`verify_interacting_qft_measurement_schemes.py`](./verify_interacting_qft_measurement_schemes.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=cfeb268378e21abcae4b14ffc832515e0eb73e3f6e4bd28cc730aeec578aab82`
- **Lean 4.36.0 Module:** [`lean/InteractingQftMeasurementSchemes.lean`](./lean/InteractingQftMeasurementSchemes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Extends Fewster-Verch measurement schemes to interacting QFTs proving Weyl CCR decoupling W(f+g) = W(f+0) W(0+g) and causal S-matrix factorization S(F_S+F_P) = S(F_S)S(F_P).

- Verified 32 exact-Q block symplectic antisymmetry, bilinearity, orthogonal decoupling sigma(f+0, 0+g) = 0, and Weyl cocycle associativity checks
- Formalized 20 Init-only Lean 4.36.0 theorems for sympDirect_decoupled, sympDirect_antisymm, and symplectic bilinearity (ALL_ZERO_BAD)
