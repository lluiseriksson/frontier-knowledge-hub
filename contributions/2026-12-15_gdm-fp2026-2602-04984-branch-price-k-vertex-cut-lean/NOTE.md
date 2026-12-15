# formal-papers-2026: Branch-and-Price for the k-Vertex Cut Problem (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Ciccarelli-Furini-Hojny), [github:google-deepmind/formal-papers-2026/2602.04984](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04984)
- **Date (UTC):** 2026-12-15T19:06:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`120a8648bb084363`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_branch_price_k_vertex_cut.py`](src/verify_gdm_branch_price_k_vertex_cut.py), [`lean/GdmBranchPriceKVertexCut.lean`](lean/GdmBranchPriceKVertexCut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04984](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04984)) formalizes Ciccarelli, Furini, and Hojny's branch-and-price algorithm for the k-vertex cut problem in Lean 4.

## Our Verified Contribution

1. **Universal Column-Generation Vertex-Cut Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Branch-and-Price k-Vertex Cut Audit (Python `0/0/0`, `120a8648bb084363`):** exact rational/integer audit.
