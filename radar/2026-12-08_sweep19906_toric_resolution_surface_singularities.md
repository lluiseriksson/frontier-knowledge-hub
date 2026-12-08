# Sweep #19906 — Semi-admissible toric resolution of Newton non-degenerate surface singularities (`arXiv:2612.11191`, Cycle #1899)

- **Date:** 2026-12-08
- **Paper:** *Semi-admissible toric resolution of Newton non-degenerate surface singularities*, `arXiv:2612.11191` (`Algebraic Geometry & Singularity Theory (math.AG)`)
- **Contribution:** [#18410 — `contributions/2026-12-08_toric_resolution_surface_singularities/NOTE.md`](../contributions/2026-12-08_toric_resolution_surface_singularities/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19936` | **Verifier SHA-256:** `1766424016cc912101322d51c0d3c78e5b964e44f8de28fed498b8780e46a8ba`
- **Verification:** **CLEAN PASS** — `python -W error verify_toric_resolution_surface_singularities.py` -> `CHECKS=67`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ToricResolutionSurfaceSingularities.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Z Stern-Brocot / Hirzebruch-Jung unimodular fan subdivisions (all adjacent 2x2 det = 1), 3D simplicial unimodular determinants, and positive balancing covectors
- Formalized 20 Init-only Lean 4.36.0 theorems for mediant determinant preservation det(u, u+v) = det(u,v) = det(u+v, v), endpoint valuation balancing, and positivity (ALL_ZERO_BAD)
