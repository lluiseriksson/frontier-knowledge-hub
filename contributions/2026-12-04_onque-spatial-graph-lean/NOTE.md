# OnQue: Spatial Memory with Query-adaptive Agentic Graphs for Streaming 3D Visual Grounding: Constructive Lean 4 Universal spatial-subgraph pruning proving retrieving `vSub < vFull` query-relevant 3D nodes guarantees strictly positive pruned context savings (`1 <= vFull - vSub` and `vSub + (vFull - vSub) = vFull`)

- **Original Paper:** Jaeyoon Lee, Hojoon Jung, Woohyeon Kim, Jihyong Oh, Jongwon Choi, [arXiv:2612.01380](https://arxiv.org/abs/2612.01380)
- **Date (UTC):** 2026-12-04T09:45:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a972b2dd585322cb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_onque_spatial_graph.py`](src/verify_onque_spatial_graph.py), [`lean/OnqueSpatialGraph.lean`](lean/OnqueSpatialGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jaeyoon Lee, Hojoon Jung, Woohyeon Kim, Jihyong Oh, Jongwon Choi ([arXiv:2612.01380](https://arxiv.org/abs/2612.01380), *OnQue: Spatial Memory with Query-adaptive Agentic Graphs for Streaming 3D Visual Grounding*) study OnQue: Spatial Memory with Query-adaptive Agentic Graphs for Streaming 3D Visual Grounding.

## Our Verified Contribution

1. **Universal spatial-subgraph pruning proving retrieving `vSub < vFull` query-relevant 3D nodes guarantees strictly positive pruned context savings (`1 <= vFull - vSub` and `vSub + (vFull - vSub) = vFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (OnQue Query-Adaptive 3D Spatial-Memory Subgraph Reduction) (Python `0/0/0`, `a972b2dd585322cb`):** exact-Q/integer verification.
