# Strong Edge-Colouring of Graphs with Forbidden Induced Stars (`arXiv:2612.09037`)

- **Cycle:** `#3104` | **Contrib:** `#24994` | **Sweep:** `#27785`
- **Opportunity ID:** `OPP-2026-12-10-27690`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_forbidden_star_strong_edge.py`](./verify_forbidden_star_strong_edge.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f4e6a68c6312640ea054837ef3842158d90a11b3fc07ea75b9577919e895774d`
- **Lean 4.36.0 Module:** [`ForbiddenStarStrongEdge.lean`](./ForbiddenStarStrongEdge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Erdos-Nesetril piecewise bound M_D eq:EN, star-free constant ordering 5/4 < 25/18 < 49/32 thm:staroverview, and universal clique-load bound eq:loadglobal.

- Verified 3 exact-Q extremal graph-coloring suites confirming exact even/odd M_D parity polynomials, star-free C_4/C_5 asymptotic coefficients, and clique-load gap (Delta-q)(Delta-q+1)/2 >= 0
- Formalized 20 Init-only Lean 4.36.0 theorems including clique_load_gap_identity, consecutive_int_prod_nonneg, and clique_load_universal_bound (ALL_ZERO_BAD)
