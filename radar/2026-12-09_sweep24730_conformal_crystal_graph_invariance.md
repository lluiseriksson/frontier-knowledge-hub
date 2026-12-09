# Sweep #24730 — Conformal Crystal Graph Transformer with Robust Encoding of Periodic Invariance (`arXiv:2612.10046`, Cycle #2719)

- **Date:** 2026-12-09
- **Paper:** *Conformal Crystal Graph Transformer with Robust Encoding of Periodic Invariance*, `arXiv:2612.10046` (`Machine Learning & Materials Science, Periodic Crystal Invariance & Conformal Energy (cs.LG)`)
- **Contribution:** [#22324 — `contributions/2026-12-09_conformal_crystal_graph_invariance/NOTE.md`](../contributions/2026-12-09_conformal_crystal_graph_invariance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24635` | **Verifier SHA-256:** `fdc3d3bd57601bd6f64174b0d95f370aa6090fe1f0a46cb14f5d34d985429d59`
- **Verification:** **CLEAN PASS** — `python -W error verify_conformal_crystal_graph.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConformalCrystalGraphInvariance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over Z^3 periodic shifts, 3 scale factors s preserving E_D / A_dom, and 4 monotone reciprocal weights w^r_j <= 1
- Formalized 20 Init-only Lean 4.36.0 theorems including sqDist3_translation_invariant, dirichletNum_scale_squared, and triangle_area_scale_sq (ALL_ZERO_BAD)
