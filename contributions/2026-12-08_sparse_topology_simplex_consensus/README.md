# Cycle #2135 — Sparse Topology Simplex Preservation & Consensus Mixing (`arXiv:2612.11455`)

- **Paper:** Yin-Kuan Liang, Yan Gao, Yang Long, *Collaboration without Representation Alignment: Sparse Prediction Topology Learning for Vertical Graph Views*, [`arXiv:2612.11455`](https://arxiv.org/abs/2612.11455) (`cs.LG`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_sparse_topology_simplex_consensus.py`](./verify_sparse_topology_simplex_consensus.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SparseTopologySimplexConsensus.lean`](./lean/SparseTopologySimplexConsensus.lean)

## Verified Core Results
1. **Simplex-Preserving Normalized Consensus (`appendix.tex`):** Exact rational checks on reliability weighting $\bar r_i = \max(r_i, 10^{-3}) > 0$, $\alpha_{ij} = \bar r_j / \sum_{\ell} \bar r_\ell \in (0, 1]$, and convex update $P_i^{(k+1)} = \eta P_i^{(k)} + (1 - \eta) \sum_j \alpha_{ij} P_j^{(k)}$ preserving probability simplex sums $\sum_c P_i^{(k+1)}[c] = 1$.
2. **Graph Edge & Degree Budget Invariants (`eq:topology_objective`):** Exact check on sparse degree caps and unit-sum conservation cleanly in $\mathbb{Q}$.
