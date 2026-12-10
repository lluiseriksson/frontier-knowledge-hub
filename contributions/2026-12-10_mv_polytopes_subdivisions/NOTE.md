# Subdivisions of MV Polytopes and Permutohedra (`arXiv:2612.09254`)

- **Cycle:** `#3034` | **Contrib:** `#24549` | **Sweep:** `#27270`
- **Opportunity ID:** `OPP-2026-12-10-27175`
- **Domain:** `Combinatorics & Representation Theory (math.CO; math.RT)`
- **Python Verifier (`-W error`):** [`verify_mv_polytopes.py`](./verify_mv_polytopes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=12386dea7d95d3198d31c0983e1ad1a3ed15e8759298f445ce20dd1385d4f3c0`
- **Lean 4.36.0 Module:** [`MVPolytopesSubdivisions.lean`](./MVPolytopesSubdivisions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3-term Plucker quadratic identity on 2x4 coordinates eq:3termplucks, tropical Plucker minimum relation M_b + M_{ac} = min(M_{ab}+M_c, M_{bc}+M_a) eq:MVtroppluck, M-inequality chamber edge nonnegativity eq:Minequality, and type-A fundamental weight sum w(rho) = sum w(omega_i) eq:decompVertex.

- Verified 3 exact-Q/combinatorial suites covering 3-term Plucker minors, S_3 BZ tropical M-inequalities, and A_3 fundamental weight vertices
- Formalized 20 Init-only Lean 4.36.0 theorems including plucker_three_term_points, tropical_plucker_le_left, and active_interval_split_cancel (ALL_ZERO_BAD)
