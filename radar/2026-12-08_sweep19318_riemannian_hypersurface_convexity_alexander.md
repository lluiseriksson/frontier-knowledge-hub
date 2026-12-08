# Sweep #19318 — Convexity of Hypersurfaces in Riemannian Manifolds (`arXiv:2612.11645`, Cycle #1756)

- **Date:** 2026-12-08
- **Paper:** *Convexity of Hypersurfaces in Riemannian Manifolds*, `arXiv:2612.11645` (`Riemannian Geometry & Global Convexity (math.DG)`)
- **Contribution:** [#17927 — `contributions/2026-12-08_riemannian_hypersurface_convexity_alexander/NOTE.md`](../contributions/2026-12-08_riemannian_hypersurface_convexity_alexander/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19348` | **Verifier SHA-256:** `2e9f992693ee9c2bf7307fdc520a62a794108dd99f5507bf381ab53368cee8fd`
- **Verification:** **CLEAN PASS** — `python -W error verify_riemannian_hypersurface_convexity_alexander.py` -> `CHECKS=45`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RiemannianHypersurfaceConvexityAlexander.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Gauss curvature identities Ric_Gamma >= (n-2)k and Scal_Gamma >= (n-1)(n-2)k for semidefinite second fundamental form II across k in {-1, 0, 1}
- Confirmed invariance of Ric_Gamma and Scal_Gamma under normal-sign flip II -> -II alongside rational hemisphere convex-ball radius brackets pi/(2*sqrt(k))
- Formalized 20 Init-only Lean 4.36.0 theorems for Gauss-Ricci/Scalar inequalities, normal sign-flip parity, cylinder zero excess, and dimensional bounds (ALL_ZERO_BAD)
