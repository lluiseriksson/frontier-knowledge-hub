# Sweep #20017 — Frenkel's formula without complex analysis (`arXiv:2612.11682`, Cycle #2010)

- **Date:** 2026-12-08
- **Paper:** *Frenkel's formula without complex analysis*, `arXiv:2612.11682` (`Quantum Operator Theory & Spectral Trace Identities (quant-ph)`)
- **Contribution:** [#18521 — `contributions/2026-12-08_frenkel_operator_trace_formula/NOTE.md`](../contributions/2026-12-08_frenkel_operator_trace_formula/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20047` | **Verifier SHA-256:** `83fd6c28938618e2e65ae7d30cff0c1290d254fd535860169d73a2cb703a021b`
- **Verification:** **CLEAN PASS** — `python -W error verify_frenkel_operator_trace_formula.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FrenkelOperatorTraceFormula.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q spectral trace and C^{-1/2} A C^{-1/2} similarity congruence checks over finite-dimensional Hermitian pencils
- Formalized 20 Init-only Lean 4.36.0 theorems including eig_decomp_identity, eigPos_mul_eigNeg_zero, and eigAbs_symm (ALL_ZERO_BAD)
