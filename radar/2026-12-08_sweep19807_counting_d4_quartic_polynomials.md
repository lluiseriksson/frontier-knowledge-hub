# Sweep #19807 — Counting D_4 Quartic Polynomials (`arXiv:2612.11480`, Cycle #1800)

- **Date:** 2026-12-08
- **Paper:** *Counting D_4 Quartic Polynomials*, `arXiv:2612.11480` (`Arithmetic Statistics & Algebraic Number Theory (math.NT)`)
- **Contribution:** [#18311 — `contributions/2026-12-08_counting_d4_quartic_polynomials/NOTE.md`](../contributions/2026-12-08_counting_d4_quartic_polynomials/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19837` | **Verifier SHA-256:** `d5f73dca536c2742c50d65f156d1e748e659e96f2d8a3e34e744bd115d5b4c2d`
- **Verification:** **CLEAN PASS** — `python -W error verify_counting_d4_quartic_polynomials.py` -> `CHECKS=47`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CountingD4QuarticPolynomials.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Desnanot-Jacobi identity (x^2 - 4ae)(b^2 - 4ay) - (xb - 2ad)^2 = 2a det M_F over Z alongside the two distinct forms for (X^2+1)(X^2+4) and split quartics
- Formalized 20 Init-only Lean 4.36.0 theorems for diagonal Desnanot-Jacobi factorization, Bhargava ternary form invariants, binary discriminant scaling, and height nonnegativity (ALL_ZERO_BAD)
