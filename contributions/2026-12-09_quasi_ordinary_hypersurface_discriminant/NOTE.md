# Semigroup associated with a hypersurface (`arXiv:2612.09965`)

- **Cycle:** `#2754` | **Contrib:** `#22774` | **Sweep:** `#25210`
- **Opportunity ID:** `OPP-2026-12-09-25115`
- **Domain:** `Algebraic Geometry, Quasi-Ordinary Hypersurface Semigroups (math.AG)`
- **Python Verifier (`-W error`):** [`verify_quasi_ordinary_disc.py`](./verify_quasi_ordinary_disc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ad8e3b936e0fd4b92b968712f078d2825d26d0f2b90873d2093c0748ae6790d1`
- **Lean 4.36.0 Module:** [`lean/QuasiOrdinaryHypersurfaceDisc.lean`](./lean/QuasiOrdinaryHypersurfaceDisc.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Vandermonde discriminant m^{n(n-1)} scaling (18225/256) & shift invariance, <4,6,13> Frobenius conductor (15), and homogeneous degree.

- Verified 3 exact-Q/Z suites covering 4-branch Vandermonde scaling/shift (18225/256), <4,6,13> semigroup conductor (15), and homogeneous degree-4 transform
- Formalized 20 Init-only Lean 4.36.0 theorems including vander3Sq_scale, vander3Sq_shift_inv, and vander3Sq_distinct_pos (ALL_ZERO_BAD)
