# On hypergraphs with cliques of size $p+1$ among any $kp+1$ vertices (`arXiv:2612.17212`)

- **Cycle:** `#3560` | **Contrib:** `#27675` | **Sweep:** `#30911`
- **Opportunity ID:** `OPP-2026-12-11-30371`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_hypergraph_cliques_kp_plus_one.py`](./verify_hypergraph_cliques_kp_plus_one.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=619853cac7209caad88a6a0fa2877631bbcf6094b07b568d4ab012ecd2ce26af`
- **Lean 4.36.0 Module:** [`HypergraphCliquesKpPlusOne.lean`](./HypergraphCliquesKpPlusOne.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Turan-type equipartition & Pascal edge-difference identities for hypergraph cliques in (kp+1)-sets (eq-expression-number edges, eq:difference-g-values, eq:claim-1-lem3-to-show): block sum (n - kq) + (k(q+1) - n) = k, vertex conservation, and Markov tail ratio 2/3 < 1.

- Verified 3 exact-Q hypergraph-extremal suites confirming Turan equipartition edge sums, Pascal C(m,r) - C(m-1,r) = C(m-1,r-1), and Markov thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including equipartition_vertex_sum, equipartition_block_count_sum, and clique_window_subset (ALL_ZERO_BAD)
