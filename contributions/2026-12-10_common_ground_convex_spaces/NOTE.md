# Common Ground Is Convex: Agreement Across Agents' Conceptual Spaces, with Evidence from Color Naming (`arXiv:2612.09331`)

- **Cycle:** `#3001` | **Contrib:** `#24146` | **Sweep:** `#26792`
- **Opportunity ID:** `OPP-2026-12-10-26697`
- **Domain:** `Computational Geometry & Cognitive Science (cs.CG)`
- **Python Verifier (`-W error`):** [`verify_common_ground_convex.py`](./verify_common_ground_convex.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8e0505e1f2982e734a9e88d8787e07841801e904e93572fe0511bc5fa4d7942b`
- **Lean 4.36.0 Module:** [`CommonGroundConvexSpaces.lean`](./CommonGroundConvexSpaces.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies anisotropic Mahalanobis pullback ||v||_M = ||Av||_2 lem:pullback, Kantorovich anti-eigenvalue inequality (lmin+lmax)^2 (v^T M v)^2 >= 4 lmin lmax ||v||^2 ||Mv||^2 lem:antieigen, and convex Voronoi cell segment membership.

- Verified 3 exact-Q suites covering M = A^T A Mahalanobis norms, Kantorovich defect identity, and convex Voronoi halfspace closure
- Formalized 20 Init-only Lean 4.36.0 theorems including kantorovich_two_eigen, spectral_interval_quadratic, and voronoi_halfspace_diff (ALL_ZERO_BAD)
