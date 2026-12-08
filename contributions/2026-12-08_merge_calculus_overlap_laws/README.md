# Cycle #2105 — Neural Graph Merge Calculus Convex Overlap Recursion (`arXiv:2612.11518`)

- **Paper:** Haosong Zhang, Shenxi Wu, Zhiyuan Che, Xi Chen, Wei Lin, Yichi Zhang, *A Unified Merge Calculus for Learning-Rate Scaling on Neural Computation Graphs*, [`arXiv:2612.11518`](https://arxiv.org/abs/2612.11518) (`cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_merge_calculus_overlap_laws.py`](./verify_merge_calculus_overlap_laws.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MergeCalculusOverlapLaws.lean`](./lean/MergeCalculusOverlapLaws.lean)

## Verified Core Results
1. **Convex Parent Weight Partition (`neurips_2026.tex`):** Exact rational checks confirming $\lambda_{u|v} \ge 0$ and $\sum_{u} \lambda_{u|v} = 1$ preserve convexity and bounds $\min_u \mathcal{J}_u \le \sum_u \lambda_{u|v} \mathcal{J}_u \le \max_u \mathcal{J}_u$.
2. **Master Graph Overlap Recursion & Path Product (`eq:master-overlap-recursion`):** Exact check on $\mathcal{J}_v = \gamma_v \sum_u \lambda_{u|v} \mathcal{J}_u + \varepsilon_v$, uniform-sum collapse when $\mathcal{J}_u = J$, and path weight $\omega(p) = (\prod \lambda)(\prod \gamma)$ multiplicativity.
