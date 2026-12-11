# Sweep #30911 — On hypergraphs with cliques of size $p+1$ among any $kp+1$ vertices (`arXiv:2612.17212`, Cycle #3560)

- **Date:** 2026-12-11
- **Paper:** *On hypergraphs with cliques of size $p+1$ among any $kp+1$ vertices*, `arXiv:2612.17212` (`Combinatorics (math.CO)`)
- **Contribution:** [#27675 — `contributions/2026-12-11_hypergraph_cliques_kp_plus_one/NOTE.md`](../contributions/2026-12-11_hypergraph_cliques_kp_plus_one/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30371` | **Verifier SHA-256:** `619853cac7209caad88a6a0fa2877631bbcf6094b07b568d4ab012ecd2ce26af`
- **Verification:** **CLEAN PASS** — `python -W error verify_hypergraph_cliques_kp_plus_one.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HypergraphCliquesKpPlusOne.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q hypergraph-extremal suites confirming Turan equipartition edge sums, Pascal C(m,r) - C(m-1,r) = C(m-1,r-1), and Markov thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including equipartition_vertex_sum, equipartition_block_count_sum, and clique_window_subset (ALL_ZERO_BAD)
