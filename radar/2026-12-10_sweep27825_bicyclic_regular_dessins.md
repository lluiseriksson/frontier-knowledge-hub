# Sweep #27825 — Complete regular dessins and non-metacyclic bicyclic 2-groups (`arXiv:2612.08937`, Cycle #3144)

- **Date:** 2026-12-10
- **Paper:** *Complete regular dessins and non-metacyclic bicyclic 2-groups*, `arXiv:2612.08937` (`Group Theory (math.GR)`)
- **Contribution:** [#25034 — `contributions/2026-12-10_bicyclic_regular_dessins/NOTE.md`](../contributions/2026-12-10_bicyclic_regular_dessins/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27730` | **Verifier SHA-256:** `bb844e3a5e29b3c4a2e8b50cf5d1b003606fee81001d1f5e2a601abcd6f2419d`
- **Verification:** **CLEAN PASS** — `python -W error verify_bicyclic_regular_dessins.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BicyclicRegularDessins.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial 2-group suites confirming K_{2^e,2^f} edge/vertex dominance, dihedral inversion parity preservation, and automorphism group order bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including bipartite_dessin_edge_pow_add, bipartite_vertices_le_edges, and parity_quad_count_pow (ALL_ZERO_BAD)
