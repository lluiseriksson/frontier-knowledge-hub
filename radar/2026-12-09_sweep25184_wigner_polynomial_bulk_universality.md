# Sweep #25184 — Bulk universality for polynomials of Wigner matrices (`arXiv:2612.10014`, Cycle #2728)

- **Date:** 2026-12-09
- **Paper:** *Bulk universality for polynomials of Wigner matrices*, `arXiv:2612.10014` (`Probability & Mathematical Physics, Polynomials of Wigner Matrices (math.PR, math-ph)`)
- **Contribution:** [#22748 — `contributions/2026-12-09_wigner_polynomial_bulk_universality/NOTE.md`](../contributions/2026-12-09_wigner_polynomial_bulk_universality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25089` | **Verifier SHA-256:** `7bf31998a0b2d008a3374836df501f2cb967207af5aff2e51adc3264ce29a749`
- **Verification:** **CLEAN PASS** — `python -W error verify_wigner_poly_universality.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WignerPolynomialBulkUniversality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over N=2..16 trace moments, symmetric 2x2 Jordan-polynomial Hermiticity, and 9 kernel test vectors
- Formalized 20 Init-only Lean 4.36.0 theorems including sym2QuadTrace_nonneg, wigner_trace_upper_cleared, and common_kernel_unique_zero (ALL_ZERO_BAD)
