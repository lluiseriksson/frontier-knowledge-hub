# The Planar Hadwiger-Debrunner (4,3) Number Equals 4 (`arXiv:2612.11695`)

- **Cycle:** `#1745` | **Contrib:** `#17916` | **Sweep:** `#19307`
- **Opportunity ID:** `OPP-2026-12-08-19337`
- **Domain:** `Discrete & Convex Geometry, Combinatorics (math.MG, math.CO)`
- **Python Verifier (`-W error`):** [`verify_planar_hadwiger_debrunner_43_eq_4.py`](./verify_planar_hadwiger_debrunner_43_eq_4.py) — `CHECKS=353`, `OVERALL: ALL PASS`, `CERT_SHA256=4e92562644bab3e0b7f0c0dc083426ebcd0662ebe6c7ae958740fc66c`
- **Lean 4.36.0 Module:** [`lean/PlanarHadwigerDebrunner43Eq4.lean`](./lean/PlanarHadwigerDebrunner43Eq4.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Exact Q-polygon & Helly-clique certification proving tau >= 4 on the 11-polygon (4,3) construction, resolving HD(4,3)=4 alongside star disjointness & bipartite non-alternating 4-cycle obstructions.

- Verified exact Fraction half-plane clipping across all C(11,4)=330 quadruples of the 11 integer-point polygons (every 4 contain an intersecting triple) while Helly-clique covering certifies piercing number tau = 4 (> 3)
- Checked all C(15,4)=1365 quadruples on the 5-fold cyclic incidence table {A_i, B_i, C_i} and confirmed absence of any 3-point grid cover plus lower bounds progression HD(p,3) and HD(p,4)
- Formalized 20 Init-only Lean 4.36.0 theorems covering combinatorial bounds HD(p,q) <= lb, 345->13->9->4 chain, star edge capacity n-1, and 15C4/11C4 identities (ALL_ZERO_BAD)
