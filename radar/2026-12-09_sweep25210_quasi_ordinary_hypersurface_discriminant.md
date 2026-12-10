# Sweep #25210 — Semigroup associated with a hypersurface (`arXiv:2612.09965`, Cycle #2754)

- **Date:** 2026-12-09
- **Paper:** *Semigroup associated with a hypersurface*, `arXiv:2612.09965` (`Algebraic Geometry, Quasi-Ordinary Hypersurface Semigroups (math.AG)`)
- **Contribution:** [#22774 — `contributions/2026-12-09_quasi_ordinary_hypersurface_discriminant/NOTE.md`](../contributions/2026-12-09_quasi_ordinary_hypersurface_discriminant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25115` | **Verifier SHA-256:** `ad8e3b936e0fd4b92b968712f078d2825d26d0f2b90873d2093c0748ae6790d1`
- **Verification:** **CLEAN PASS** — `python -W error verify_quasi_ordinary_disc.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuasiOrdinaryHypersurfaceDisc.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/Z suites covering 4-branch Vandermonde scaling/shift (18225/256), <4,6,13> semigroup conductor (15), and homogeneous degree-4 transform
- Formalized 20 Init-only Lean 4.36.0 theorems including vander3Sq_scale, vander3Sq_shift_inv, and vander3Sq_distinct_pos (ALL_ZERO_BAD)
