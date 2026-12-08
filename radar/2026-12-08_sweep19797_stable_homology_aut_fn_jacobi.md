# Sweep #19797 — The Stable Homology of Aut(F_n) with Coefficients in the Spaces of Jacobi Diagrams (`arXiv:2612.11512`, Cycle #1790)

- **Date:** 2026-12-08
- **Paper:** *The Stable Homology of Aut(F_n) with Coefficients in the Spaces of Jacobi Diagrams*, `arXiv:2612.11512` (`Algebraic Topology & Group Cohomology (math.AT, math.GR)`)
- **Contribution:** [#18301 — `contributions/2026-12-08_stable_homology_aut_fn_jacobi/NOTE.md`](../contributions/2026-12-08_stable_homology_aut_fn_jacobi/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19827` | **Verifier SHA-256:** `259d8dc23dac475044a30ae8901c7601f17f2fa3348bb5a6e033692d3206a013`
- **Verification:** **CLEAN PASS** — `python -W error verify_stable_homology_aut_fn_jacobi.py` -> `CHECKS=81`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StableHomologyAutFnJacobi.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified vanishing windows, exact Betti tables for A_2 (i=3) and A_3 (i=3,5), bidegree (5,3) non-surjectivity gap, and trivalent/univalent Jacobi degree partitions
- Formalized 20 Init-only Lean 4.36.0 theorems for Djament degree sums, Jacobi polynomial degree bounds, and vanishing-window step laws (ALL_ZERO_BAD)
