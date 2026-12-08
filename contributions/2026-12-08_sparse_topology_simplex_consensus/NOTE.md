# Collaboration without Representation Alignment: Sparse Prediction Topology Learning for Vertical Graph Views (`arXiv:2612.11455`)

- **Cycle:** `#2135` | **Contrib:** `#18801` | **Sweep:** `#20587`
- **Opportunity ID:** `OPP-2026-12-08-20617`
- **Domain:** `Vertical Graph Consensus & Simplex Preservation (cs.LG, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_sparse_topology_simplex_consensus.py`](./verify_sparse_topology_simplex_consensus.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=8030fc261f205fe2bb61f9ae97d73af183dddcbdd46bd89f66fa0e76cf3abaa5`
- **Lean 4.36.0 Module:** [`lean/SparseTopologySimplexConsensus.lean`](./lean/SparseTopologySimplexConsensus.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies reliability-clipped positive weights r_bar = max(r, eps) and consensus update simplex conservation across graph topologies.

- Verified 4 exact-Q normalized simplex updates across eta in [0, 1] preserving nonnegativity and unit probability sums
- Formalized 20 Init-only Lean 4.36.0 theorems including clipRel_pos, mixSimplex_sum_conserve, and mixSimplex_upper (ALL_ZERO_BAD)
