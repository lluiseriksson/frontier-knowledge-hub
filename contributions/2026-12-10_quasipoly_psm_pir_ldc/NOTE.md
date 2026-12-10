# Quasipolynomial-size Private Simultaneous Messages, Improved PIR and LDC (`arXiv:2612.15483`)

- **Cycle:** `#3364` | **Contrib:** `#25949` | **Sweep:** `#28935`
- **Opportunity ID:** `OPP-2026-12-10-28840`
- **Domain:** `Cryptography and Security (cs.CR); Computational Complexity (cs.CC); Information Theory (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_quasipoly_psm_pir_ldc.py`](./verify_quasipoly_psm_pir_ldc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d2405f6a5ff7f68c42bdf7975d7282cff1ff79dc59adf9da7bad74e9b54707f4`
- **Lean 4.36.0 Module:** [`QuasipolyPsmPirLdc.lean`](./QuasipolyPsmPirLdc.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies F_2 additive monomial share garbling W_T = d_T + c_T u^T across all 8 assignments (lem:function-from-monomials), Fourier sign-monomial OR identity (eq:intro-decoding), and quasipolynomial 2^49 < 128^3 * 2^64 domination over BKN.

- Verified 3 exact cryptographic-complexity suites confirming F_2 additive garbling reconstruction, Fourier decoding, and 2^49 vs 2^85 exponent gap at n=128
- Formalized 20 Init-only Lean 4.36.0 theorems including additive_garbling_reconstruct, psm_128_quasipoly_lt_exp, and zero_correlation_balance (ALL_ZERO_BAD)
