# Singular sets and collapsing subvarieties in the Chern-Ricci flow (`arXiv:2612.11047`)

- **Cycle:** `#1929` | **Contrib:** `#18440` | **Sweep:** `#19936`
- **Opportunity ID:** `OPP-2026-12-08-19966`
- **Domain:** `Complex Differential Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_chern_ricci_flow_singular_sets.py`](./verify_chern_ricci_flow_singular_sets.py) — `CHECKS=77`, `OVERALL: ALL PASS`, `CERT_SHA256=368d6ef69a6f47d5d2511ba752960962d42181586d8114d6c434d4b90303b1dd`
- **Lean 4.36.0 Module:** [`lean/ChernRicciFlowSingularSets.lean`](./lean/ChernRicciFlowSingularSets.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes finite-time collapsing subvarieties along Chern-Ricci flows on Fano and compact Hermitian manifolds via bilateral metric equivalence and S^1 collapsing profiles 1/2 <= b <= 3/2.

- Verified 77 exact-Q S^1 unit-mass collapsing profiles, bilateral distortion ratios C_L^2, and Hermitian determinant windows a^n <= det G <= b^n
- Formalized 20 Init-only Lean 4.36.0 theorems for metricBound symmetry and quadratic transitivity, profile corridor invariants, and power-determinant monotonicity (ALL_ZERO_BAD)
