# Frenkel's formula without complex analysis (`arXiv:2612.11682`)

- **Cycle:** `#2010` | **Contrib:** `#18521` | **Sweep:** `#20017`
- **Opportunity ID:** `OPP-2026-12-08-20047`
- **Domain:** `Quantum Operator Theory & Spectral Trace Identities (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_frenkel_operator_trace_formula.py`](./verify_frenkel_operator_trace_formula.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=83fd6c28938618e2e65ae7d30cff0c1290d254fd535860169d73a2cb703a021b`
- **Lean 4.36.0 Module:** [`lean/FrenkelOperatorTraceFormula.lean`](./lean/FrenkelOperatorTraceFormula.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies Girardi's real-variable Hermitian positive-part step integral int_0^inf n_+(X - sI) ds = Tr(X_+) and pencil congruence Tr(A C^-1) without contour integration.

- Verified 8 exact-Q spectral trace and C^{-1/2} A C^{-1/2} similarity congruence checks over finite-dimensional Hermitian pencils
- Formalized 20 Init-only Lean 4.36.0 theorems including eig_decomp_identity, eigPos_mul_eigNeg_zero, and eigAbs_symm (ALL_ZERO_BAD)
