# Semi-admissible toric resolution of Newton non-degenerate surface singularities (`arXiv:2612.11191`)

- **Cycle:** `#1899` | **Contrib:** `#18410` | **Sweep:** `#19906`
- **Opportunity ID:** `OPP-2026-12-08-19936`
- **Domain:** `Algebraic Geometry & Singularity Theory (math.AG)`
- **Python Verifier (`-W error`):** [`verify_toric_resolution_surface_singularities.py`](./verify_toric_resolution_surface_singularities.py) — `CHECKS=67`, `OVERALL: ALL PASS`, `CERT_SHA256=1766424016cc912101322d51c0d3c78e5b964e44f8de28fed498b8780e46a8ba`
- **Lean 4.36.0 Module:** [`lean/ToricResolutionSurfaceSingularities.lean`](./lean/ToricResolutionSurfaceSingularities.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves non-convenient isolated Newton non-degenerate surface singularities x^a z^d, y^b z^c satisfy a = 1 or b = 1 and constructs explicit small regular semi-admissible unimodular toric fans.

- Verified exact Z Stern-Brocot / Hirzebruch-Jung unimodular fan subdivisions (all adjacent 2x2 det = 1), 3D simplicial unimodular determinants, and positive balancing covectors
- Formalized 20 Init-only Lean 4.36.0 theorems for mediant determinant preservation det(u, u+v) = det(u,v) = det(u+v, v), endpoint valuation balancing, and positivity (ALL_ZERO_BAD)
