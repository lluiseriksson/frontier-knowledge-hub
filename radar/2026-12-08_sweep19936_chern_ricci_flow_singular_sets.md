# Sweep #19936 — Singular sets and collapsing subvarieties in the Chern-Ricci flow (`arXiv:2612.11047`, Cycle #1929)

- **Date:** 2026-12-08
- **Paper:** *Singular sets and collapsing subvarieties in the Chern-Ricci flow*, `arXiv:2612.11047` (`Complex Differential Geometry (math.DG)`)
- **Contribution:** [#18440 — `contributions/2026-12-08_chern_ricci_flow_singular_sets/NOTE.md`](../contributions/2026-12-08_chern_ricci_flow_singular_sets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19966` | **Verifier SHA-256:** `368d6ef69a6f47d5d2511ba752960962d42181586d8114d6c434d4b90303b1dd`
- **Verification:** **CLEAN PASS** — `python -W error verify_chern_ricci_flow_singular_sets.py` -> `CHECKS=77`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ChernRicciFlowSingularSets.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 77 exact-Q S^1 unit-mass collapsing profiles, bilateral distortion ratios C_L^2, and Hermitian determinant windows a^n <= det G <= b^n
- Formalized 20 Init-only Lean 4.36.0 theorems for metricBound symmetry and quadratic transitivity, profile corridor invariants, and power-determinant monotonicity (ALL_ZERO_BAD)
