# Cycle #1356 — Modularity and Hypercube Characterizations for $k$-Median Graphs

- **Source:** [arXiv:2612.06800](https://arxiv.org/abs/2612.06800) (`math.CO`)
- **Authors:** Meilin Yan, Yan-Ting Xie, Zhaoman Huang, Shou-Jun Xu
- **Scope:** Exact all-pairs BFS distance verification of `lem:distance-facts` ($0 \le |d(x,u) - d(x,v)| \le 1$, bipartiteness equivalence), modularity vs. $Q_3^-$ and $K_{2,3}$-freeness (`thm:problem1`, `thm:hypercube-main`) on $Q_1..Q_4, Q_3^-, K_{2,3}, C_5$, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, zero float): [`verify_k_median_modularity_hypercubes.py`](verify_k_median_modularity_hypercubes.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`KMedianModularityHypercubes.lean`](lean/KMedianModularityHypercubes.lean)
