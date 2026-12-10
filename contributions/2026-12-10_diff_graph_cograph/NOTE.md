# Cograph and Chordality Structure of Difference Graph of Finite Groups (`arXiv:2612.08994`)

- **Cycle:** `#3124` | **Contrib:** `#25014` | **Sweep:** `#27805`
- **Opportunity ID:** `OPP-2026-12-10-27710`
- **Domain:** `Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_diff_graph_cograph.py`](./verify_diff_graph_cograph.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=852b162b4a45521f041efb7102a1b90914194141f4d21d314c3951da16a500e8`
- **Lean 4.36.0 Module:** [`DiffGraphCograph.lean`](./DiffGraphCograph.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies D(Z_{pq}) = K_{p-1, q-1} complete-bipartite cograph isomorphism thm:C, empty D(Z_{p^k}) on prime powers thm:A, and exact |E(P)| + |E(D)| = |E(P_E)| decomposition.

- Verified 3 exact finite-group graph suites confirming (p-1)*(q-1) edges and P4-freeness of D(Z_{pq}), empty difference graph on Z_{p^k}, and edge partition on Z_{30}
- Formalized 20 Init-only Lean 4.36.0 theorems including cyclic_pq_bipartition_order, difference_graph_edge_partition, and complete_bipartite_edges_pq (ALL_ZERO_BAD)
