# Illumination of Real and Complex 1-Symmetric Convex Bodies (`arXiv:2612.09059`)

- **Cycle:** `#3092` | **Contrib:** `#24982` | **Sweep:** `#27773`
- **Opportunity ID:** `OPP-2026-12-10-27678`
- **Domain:** `Metric Geometry (math.MG)`
- **Python Verifier (`-W error`):** [`verify_symmetric_convex_illum.py`](./verify_symmetric_convex_illum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cf2d87349000029260a37456dca145c412636c56c3ca8194a21ad9078e9c7e97`
- **Lean 4.36.0 Module:** [`SymmetricConvexIllum.lean`](./SymmetricConvexIllum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies real and fractional illumination upper bounds 3*2^(n-2) + 1 < 2^n for n >= 4 thm:real/thm:fractional, complex universal family 2^(n+1)-1 thm:universal, and dual LP weight check.

- Verified 3 exact-Q discrete-geometry suites confirming strict 2^n - (3*2^(n-2)+1) = 2^(n-2) - 1 >= 3 gap for n=4..11, complex polydisk separation, and fractional illumination mass 13 in R^4
- Formalized 20 Init-only Lean 4.36.0 theorems including real_illum_beats_cube, real_illum_gap_identity, and pow_two_n_ge_four (ALL_ZERO_BAD)
