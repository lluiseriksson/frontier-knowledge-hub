# How to Guide Relation-Free Graphs? Coverage-Aware Graph Retrieval-Augmented Generation via Syntax-Constrained Propagation: Constructive Lean 4 Universal graph-coverage partition proving covered plus unvisited nodes (`nVis + nUnvis = nV`) bounds retrieved node coverage (`nVis <= nV`) and uniquely fixes uncovered remainder (`nUnvis = nV - nVis`)

- **Original Paper:** Jiyu Tian, Liming Chen, [arXiv:2612.01979](https://arxiv.org/abs/2612.01979)
- **Date (UTC):** 2026-12-04T09:44:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c81aeb1448a1c2ea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cov_graph_rag.py`](src/verify_cov_graph_rag.py), [`lean/CovGraphRag.lean`](lean/CovGraphRag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiyu Tian, Liming Chen ([arXiv:2612.01979](https://arxiv.org/abs/2612.01979), *How to Guide Relation-Free Graphs? Coverage-Aware Graph Retrieval-Augmented Generation via Syntax-Constrained Propagation*) study How to Guide Relation-Free Graphs? Coverage-Aware Graph Retrieval-Augmented Generation via Syntax-Constrained Propagation.

## Our Verified Contribution

1. **Universal graph-coverage partition proving covered plus unvisited nodes (`nVis + nUnvis = nV`) bounds retrieved node coverage (`nVis <= nV`) and uniquely fixes uncovered remainder (`nUnvis = nV - nVis`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coverage-Aware Graph-RAG Syntax-Constrained Propagation Partition) (Python `0/0/0`, `c81aeb1448a1c2ea`):** exact-Q/integer verification.
