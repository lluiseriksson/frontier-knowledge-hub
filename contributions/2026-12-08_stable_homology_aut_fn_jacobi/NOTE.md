# The Stable Homology of Aut(F_n) with Coefficients in the Spaces of Jacobi Diagrams (`arXiv:2612.11512`)

- **Cycle:** `#1790` | **Contrib:** `#18301` | **Sweep:** `#19797`
- **Opportunity ID:** `OPP-2026-12-08-19827`
- **Domain:** `Algebraic Topology & Group Cohomology (math.AT, math.GR)`
- **Python Verifier (`-W error`):** [`verify_stable_homology_aut_fn_jacobi.py`](./verify_stable_homology_aut_fn_jacobi.py) — `CHECKS=81`, `OVERALL: ALL PASS`, `CERT_SHA256=259d8dc23dac475044a30ae8901c7601f17f2fa3348bb5a6e033692d3206a013`
- **Lean 4.36.0 Module:** [`lean/StableHomologyAutFnJacobi.lean`](./lean/StableHomologyAutFnJacobi.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves stable homology lim_n H_i(Aut(F_n), A_d(n)) vanishes for i <= 2 and i >= 2d+1 via Djament Tor decomposition, resolving A_2, A_3, A_4 and Sym^{>0}(V) non-surjectivity at (5,3).

- Verified vanishing windows, exact Betti tables for A_2 (i=3) and A_3 (i=3,5), bidegree (5,3) non-surjectivity gap, and trivalent/univalent Jacobi degree partitions
- Formalized 20 Init-only Lean 4.36.0 theorems for Djament degree sums, Jacobi polynomial degree bounds, and vanishing-window step laws (ALL_ZERO_BAD)
