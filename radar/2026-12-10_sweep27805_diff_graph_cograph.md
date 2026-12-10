# Sweep #27805 — Cograph and Chordality Structure of Difference Graph of Finite Groups (`arXiv:2612.08994`, Cycle #3124)

- **Date:** 2026-12-10
- **Paper:** *Cograph and Chordality Structure of Difference Graph of Finite Groups*, `arXiv:2612.08994` (`Group Theory (math.GR)`)
- **Contribution:** [#25014 — `contributions/2026-12-10_diff_graph_cograph/NOTE.md`](../contributions/2026-12-10_diff_graph_cograph/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27710` | **Verifier SHA-256:** `852b162b4a45521f041efb7102a1b90914194141f4d21d314c3951da16a500e8`
- **Verification:** **CLEAN PASS** — `python -W error verify_diff_graph_cograph.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiffGraphCograph.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact finite-group graph suites confirming (p-1)*(q-1) edges and P4-freeness of D(Z_{pq}), empty difference graph on Z_{p^k}, and edge partition on Z_{30}
- Formalized 20 Init-only Lean 4.36.0 theorems including cyclic_pq_bipartition_order, difference_graph_edge_partition, and complete_bipartite_edges_pq (ALL_ZERO_BAD)
