# Planar Straight-line Dominance Drawings of st-Planar Graphs Always Exist (`arXiv:2612.08760`)

- **Cycle:** `#3212` | **Contrib:** `#25467` | **Sweep:** `#28338`
- **Opportunity ID:** `OPP-2026-12-10-28243`
- **Domain:** `Computational Complexity / Computational Geometry (cs.CC; cs.CG)`
- **Python Verifier (`-W error`):** [`verify_st_planar_dominance.py`](./verify_st_planar_dominance.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=36e1a6b86966a604344ecf928b60daecbe46ffa339bb6cf1e5186ba79cb4b0c1`
- **Lean 4.36.0 Module:** [`StPlanarDominance.lean`](./StPlanarDominance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies canonical x/y ordering dominance equivalence (u,v) in E^+ iff x(u)<=x(v) & y(u)<=y(v) le:same-orderings-dominance, allowed-square containment stability le:positive-to-square, and Euler planarity V - E + F = 2.

- Verified 3 exact graph-drawing suites confirming dominance characterization on chordal and asymmetric st-diamonds, unit grid box separation, and Euler V=4,E=5,F=3
- Formalized 20 Init-only Lean 4.36.0 theorems including dominance_transitive, allowed_square_gap, and face_count_nonneg (ALL_ZERO_BAD)
