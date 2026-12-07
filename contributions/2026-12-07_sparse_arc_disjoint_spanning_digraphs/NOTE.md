# Cycle #1335 — Sparse Arc-Disjoint Spanning Strong Subdigraphs in Dense Digraphs

- **Source:** [arXiv:2612.07611](https://arxiv.org/abs/2612.07611) (`math.CO`)
- **Authors:** Jia Zhou, Jørgen Bang-Jensen, Yunshu Gao
- **Scope:** Exact integer verification of dense digraph/oriented-graph thresholds ($\lambda(D) \ge k$, $\delta(D) \ge n - \ell - 1$, $\delta^0(D) \ge 2k + \ell$), explicit arc-disjoint spanning strong decompositions with $|A(H_i)| \le n + 8k + 2\ell - 10$, Bessy–Thomassé / BJHY / Kang / Bang-Jensen–Yeo bound comparisons, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer stdlib): [`verify_sparse_arc_disjoint_spanning_digraphs.py`](verify_sparse_arc_disjoint_spanning_digraphs.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`SparseArcDisjointDigraphs.lean`](lean/SparseArcDisjointDigraphs.lean)
