# Sweep #19307 — The Planar Hadwiger-Debrunner (4,3) Number Equals 4 (`arXiv:2612.11695`, Cycle #1745)

- **Date:** 2026-12-08
- **Paper:** *The Planar Hadwiger-Debrunner (4,3) Number Equals 4*, `arXiv:2612.11695` (`Discrete & Convex Geometry, Combinatorics (math.MG, math.CO)`)
- **Contribution:** [#17916 — `contributions/2026-12-08_planar_hadwiger_debrunner_43_eq_4/NOTE.md`](../contributions/2026-12-08_planar_hadwiger_debrunner_43_eq_4/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19337` | **Verifier SHA-256:** `4e92562644bab3e0b7f0c0dc083426ebcd0662ebe6c7ae958740fc66c`
- **Verification:** **CLEAN PASS** — `python -W error verify_planar_hadwiger_debrunner_43_eq_4.py` -> `CHECKS=353`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PlanarHadwigerDebrunner43Eq4.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Fraction half-plane clipping across all C(11,4)=330 quadruples of the 11 integer-point polygons (every 4 contain an intersecting triple) while Helly-clique covering certifies piercing number tau = 4 (> 3)
- Checked all C(15,4)=1365 quadruples on the 5-fold cyclic incidence table {A_i, B_i, C_i} and confirmed absence of any 3-point grid cover plus lower bounds progression HD(p,3) and HD(p,4)
- Formalized 20 Init-only Lean 4.36.0 theorems covering combinatorial bounds HD(p,q) <= lb, 345->13->9->4 chain, star edge capacity n-1, and 15C4/11C4 identities (ALL_ZERO_BAD)
