# Complete regular dessins and non-metacyclic bicyclic 2-groups (`arXiv:2612.08937`)

- **Cycle:** `#3144` | **Contrib:** `#25034` | **Sweep:** `#27825`
- **Opportunity ID:** `OPP-2026-12-10-27730`
- **Domain:** `Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_bicyclic_regular_dessins.py`](./verify_bicyclic_regular_dessins.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bb844e3a5e29b3c4a2e8b50cf5d1b003606fee81001d1f5e2a601abcd6f2419d`
- **Lean 4.36.0 Module:** [`BicyclicRegularDessins.lean`](./BicyclicRegularDessins.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies complete bipartite regular dessin edge/automorphism counts |Aut(D)| = 2^(e+f) thm:main-1, index-2 subgroup presentation in bicyclic 2-groups, and parity power identities.

- Verified 3 exact combinatorial 2-group suites confirming K_{2^e,2^f} edge/vertex dominance, dihedral inversion parity preservation, and automorphism group order bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including bipartite_dessin_edge_pow_add, bipartite_vertices_le_edges, and parity_quad_count_pow (ALL_ZERO_BAD)
