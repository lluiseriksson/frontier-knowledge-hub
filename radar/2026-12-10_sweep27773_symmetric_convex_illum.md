# Sweep #27773 — Illumination of Real and Complex 1-Symmetric Convex Bodies (`arXiv:2612.09059`, Cycle #3092)

- **Date:** 2026-12-10
- **Paper:** *Illumination of Real and Complex 1-Symmetric Convex Bodies*, `arXiv:2612.09059` (`Metric Geometry (math.MG)`)
- **Contribution:** [#24982 — `contributions/2026-12-10_symmetric_convex_illum/NOTE.md`](../contributions/2026-12-10_symmetric_convex_illum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27678` | **Verifier SHA-256:** `cf2d87349000029260a37456dca145c412636c56c3ca8194a21ad9078e9c7e97`
- **Verification:** **CLEAN PASS** — `python -W error verify_symmetric_convex_illum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SymmetricConvexIllum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q discrete-geometry suites confirming strict 2^n - (3*2^(n-2)+1) = 2^(n-2) - 1 >= 3 gap for n=4..11, complex polydisk separation, and fractional illumination mass 13 in R^4
- Formalized 20 Init-only Lean 4.36.0 theorems including real_illum_beats_cube, real_illum_gap_identity, and pow_two_n_ge_four (ALL_ZERO_BAD)
