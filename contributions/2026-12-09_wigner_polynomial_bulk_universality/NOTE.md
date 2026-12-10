# Bulk universality for polynomials of Wigner matrices (`arXiv:2612.10014`)

- **Cycle:** `#2728` | **Contrib:** `#22748` | **Sweep:** `#25184`
- **Opportunity ID:** `OPP-2026-12-09-25089`
- **Domain:** `Probability & Mathematical Physics, Polynomials of Wigner Matrices (math.PR, math-ph)`
- **Python Verifier (`-W error`):** [`verify_wigner_poly_universality.py`](./verify_wigner_poly_universality.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7bf31998a0b2d008a3374836df501f2cb967207af5aff2e51adc3264ce29a749`
- **Lean 4.36.0 Module:** [`lean/WignerPolynomialBulkUniversality.lean`](./lean/WignerPolynomialBulkUniversality.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Wigner trace bound N-1 <= E[Tr(X^2)] <= N-1+C_diag, symmetric polynomial closure, and minimal common-kernel triviality.

- Verified 3 exact-Q suites over N=2..16 trace moments, symmetric 2x2 Jordan-polynomial Hermiticity, and 9 kernel test vectors
- Formalized 20 Init-only Lean 4.36.0 theorems including sym2QuadTrace_nonneg, wigner_trace_upper_cleared, and common_kernel_unique_zero (ALL_ZERO_BAD)
