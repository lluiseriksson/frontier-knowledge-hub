# Conformal Crystal Graph Transformer with Robust Encoding of Periodic Invariance (`arXiv:2612.10046`)

- **Cycle:** `#2719` | **Contrib:** `#22324` | **Sweep:** `#24730`
- **Opportunity ID:** `OPP-2026-12-09-24635`
- **Domain:** `Machine Learning & Materials Science, Periodic Crystal Invariance & Conformal Energy (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_conformal_crystal_graph.py`](./verify_conformal_crystal_graph.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fdc3d3bd57601bd6f64174b0d95f370aa6090fe1f0a46cb14f5d34d985429d59`
- **Lean 4.36.0 Module:** [`lean/ConformalCrystalGraphInvariance.lean`](./lean/ConformalCrystalGraphInvariance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Z^3 lattice shift invariance, E_D / A_dom conformal scale invariance under scaling s, and reciprocal radius weights <= 1.

- Verified 3 exact-Q suites over Z^3 periodic shifts, 3 scale factors s preserving E_D / A_dom, and 4 monotone reciprocal weights w^r_j <= 1
- Formalized 20 Init-only Lean 4.36.0 theorems including sqDist3_translation_invariant, dirichletNum_scale_squared, and triangle_area_scale_sq (ALL_ZERO_BAD)
