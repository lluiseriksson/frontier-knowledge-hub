# Sweep #19946 — Measurement Schemes for Interacting Quantum Fields (`arXiv:2612.11197`, Cycle #1939)

- **Date:** 2026-12-08
- **Paper:** *Measurement Schemes for Interacting Quantum Fields*, `arXiv:2612.11197` (`Algebraic Quantum Field Theory (math-ph)`)
- **Contribution:** [#18450 — `contributions/2026-12-08_interacting_qft_measurement_schemes/NOTE.md`](../contributions/2026-12-08_interacting_qft_measurement_schemes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19976` | **Verifier SHA-256:** `cfeb268378e21abcae4b14ffc832515e0eb73e3f6e4bd28cc730aeec578aab82`
- **Verification:** **CLEAN PASS** — `python -W error verify_interacting_qft_measurement_schemes.py` -> `CHECKS=32`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InteractingQftMeasurementSchemes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 32 exact-Q block symplectic antisymmetry, bilinearity, orthogonal decoupling sigma(f+0, 0+g) = 0, and Weyl cocycle associativity checks
- Formalized 20 Init-only Lean 4.36.0 theorems for sympDirect_decoupled, sympDirect_antisymm, and symplectic bilinearity (ALL_ZERO_BAD)
