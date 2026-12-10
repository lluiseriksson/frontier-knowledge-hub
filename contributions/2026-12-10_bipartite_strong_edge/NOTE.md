# Compatibility Bounds for Strong Edge-Colouring of Bipartite Graphs (`arXiv:2612.09046`)

- **Cycle:** `#3099` | **Contrib:** `#24989` | **Sweep:** `#27780`
- **Opportunity ID:** `OPP-2026-12-10-27685`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_bipartite_strong_edge.py`](./verify_bipartite_strong_edge.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bfac9c1f178a8d68649cb84933b7b758dcb0fed3fb40e7fb965a1effec1287e7`
- **Lean 4.36.0 Module:** [`BipartiteStrongEdge.lean`](./BipartiteStrongEdge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies regular clique-packing factor monotonicity eq:multiple, bipartite density chromatic bound eq:mainrho, and slack polynomial nonnegativity eq:slack.

- Verified 3 exact-Q strong-edge-coloring suites confirming (R+1)/(2R+1) <= (r+1)/(2r+1) gap identity, nonnegative k>=2 slack polynomial, and pairing ceiling matching bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including clique_packing_coeff_diff, clique_packing_coeff_monotone, and slack_poly_nonneg (ALL_ZERO_BAD)
