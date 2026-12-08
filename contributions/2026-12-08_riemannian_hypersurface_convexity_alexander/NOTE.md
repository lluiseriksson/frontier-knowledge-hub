# Convexity of Hypersurfaces in Riemannian Manifolds (`arXiv:2612.11645`)

- **Cycle:** `#1756` | **Contrib:** `#17927` | **Sweep:** `#19318`
- **Opportunity ID:** `OPP-2026-12-08-19348`
- **Domain:** `Riemannian Geometry & Global Convexity (math.DG)`
- **Python Verifier (`-W error`):** [`verify_riemannian_hypersurface_convexity_alexander.py`](./verify_riemannian_hypersurface_convexity_alexander.py) — `CHECKS=45`, `OVERALL: ALL PASS`, `CERT_SHA256=2e9f992693ee9c2bf7307fdc520a62a794108dd99f5507bf381ab53368cee8fd`
- **Lean 4.36.0 Module:** [`lean/RiemannianHypersurfaceConvexityAlexander.lean`](./lean/RiemannianHypersurfaceConvexityAlexander.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Extends Sacksteder and do Carmo-Warner convexity theorems to Cartan-Hadamard manifolds under Ric_Gamma >= (n-2)k and resolves Alexander's question via non-convex counterexamples.

- Verified exact Gauss curvature identities Ric_Gamma >= (n-2)k and Scal_Gamma >= (n-1)(n-2)k for semidefinite second fundamental form II across k in {-1, 0, 1}
- Confirmed invariance of Ric_Gamma and Scal_Gamma under normal-sign flip II -> -II alongside rational hemisphere convex-ball radius brackets pi/(2*sqrt(k))
- Formalized 20 Init-only Lean 4.36.0 theorems for Gauss-Ricci/Scalar inequalities, normal sign-flip parity, cylinder zero excess, and dimensional bounds (ALL_ZERO_BAD)
