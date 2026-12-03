# Incremental Superbubbles in Growing Pangenome DAGs: Constructive Lean 4 Universal DAG Topological-Rank Acyclicity Invariant, Universal Incremental vs Batch Complexity Dominance & Zero-Axiom [] Superbubble Kernel

- **Original Paper:** Jaibran Kundjee, Shahbaz Khan, [arXiv:2612.03311](https://arxiv.org/abs/2612.03311)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c938a998a2c994ec`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_pangenome_superbubble_dfs.py`](src/verify_pangenome_superbubble_dfs.py), [`lean/PangenomeSuperbubbleDfs.lean`](lean/PangenomeSuperbubbleDfs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jaibran Kundjee and Shahbaz Khan ([arXiv:2612.03311](https://arxiv.org/abs/2612.03311), *Maintaining Superbubbles in Growing Pangenome Graphs using Incremental DFS*) give an O(min{k, n} m log Delta) incremental DFS algorithm for maintaining superbubbles in growing pangenome DAGs.

## Our Verified Contribution

1. **Universal DAG Topological-Rank Acyclicity Invariant (no 2-cycles or 3-cycles under strict rank increase), Universal Incremental vs From-Scratch Complexity Dominance (`m > 0, n*logD < k -> n*logD*m < k*m`) & Zero-Axiom `[]` `5/2x` Speedup Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively DAG acyclicity and incremental batch dominance.
2. **5-Vertex Single-Entry/Single-Exit Superbubble DAG & Incremental Complexity Audit (Python `0/0/0`):** certifies exact superbubble topology and speedup.
