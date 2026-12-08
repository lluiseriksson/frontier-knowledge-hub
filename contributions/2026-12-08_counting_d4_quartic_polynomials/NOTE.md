# Counting D_4 Quartic Polynomials (`arXiv:2612.11480`)

- **Cycle:** `#1800` | **Contrib:** `#18311` | **Sweep:** `#19807`
- **Opportunity ID:** `OPP-2026-12-08-19837`
- **Domain:** `Arithmetic Statistics & Algebraic Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_counting_d4_quartic_polynomials.py`](./verify_counting_d4_quartic_polynomials.py) — `CHECKS=47`, `OVERALL: ALL PASS`, `CERT_SHA256=d5f73dca536c2742c50d65f156d1e748e659e96f2d8a3e34e744bd115d5b4c2d`
- **Lean 4.36.0 Module:** [`lean/CountingD4QuarticPolynomials.lean`](./lean/CountingD4QuarticPolynomials.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Desnanot-Jacobi ternary quadratic form encodings of quartic resolvents and non-injective decomposable D4 quartic parametrization families.

- Verified exact Desnanot-Jacobi identity (x^2 - 4ae)(b^2 - 4ay) - (xb - 2ad)^2 = 2a det M_F over Z alongside the two distinct forms for (X^2+1)(X^2+4) and split quartics
- Formalized 20 Init-only Lean 4.36.0 theorems for diagonal Desnanot-Jacobi factorization, Bhargava ternary form invariants, binary discriminant scaling, and height nonnegativity (ALL_ZERO_BAD)
