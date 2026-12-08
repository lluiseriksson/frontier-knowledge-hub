# Sweep #19295 — SWIMLS Fischer Adjointness & Sharp Komargodski-Levin Order alpha > k (`arXiv:2612.08061`, Cycle #1733)

- **Date:** 2026-12-08
- **Paper:** *Generalized Hermite-Birkhoff interpolation of arbitrary order in any dimension via singular-weight moving least squares*, `arXiv:2612.08061` (`Numerical Analysis, Approximation Theory & Polyharmonic Operators (math.NA)`)
- **Contribution:** [#17904 — `contributions/2026-12-08_swimls_hermite_birkhoff_interpolation/NOTE.md`](../contributions/2026-12-08_swimls_hermite_birkhoff_interpolation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19325` | **Lemma ID:** `LEM-2026-12-08-333317092`
- **Verification:** **CLEAN PASS** — python -W error verify_swimls_hermite_birkhoff_interpolation.py -> CHECKS=127/127, OVERALL: ALL PASS; lean -DwarningAsError=true SwimlsHermiteBirkhoffInterpolation.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `423e0455784a313b15207c050047d7693b8257d7a508ea68698ba15daa4f36a2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact multivariate polynomial verification in 2D and 3D of Fischer adjointness <q, |z|^{2l} p> = <Delta^l q, p> (lem:fischer) and monomial polyharmonic characterization sum_j floor(beta_j/2) < l
Verified 2D Fischer orthogonal split Pi_4 = ker(Delta|_{Pi_4}) + |z|^2 Pi_2 (dimensions 15 = 9 + 6) via harmonic x^4 - 6 x^2 y^2 + y^4 and sharpened Komargodski-Levin threshold alpha > k vs 2k
Formalized monomial harmonic drop sum floor(beta_j/2), 2D polynomial space dimension differences, and strict sharpAlphaThreshold k < 2*k for all k >= 3 across 20 Lean 4.36.0 theorems
