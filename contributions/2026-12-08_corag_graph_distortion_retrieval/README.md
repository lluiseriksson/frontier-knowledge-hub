# Cycle #2038 — Co-RAG Non-Empty Path Index Filtering & Dual-Encoder Cosine Bounds (`arXiv:2612.11526`)

- **Paper:** Qi Chen, Dexi Liu, *Co-RAG: Cognitive-Distortion-Aware Retrieval-Augmented Generation for Emotional Support*, [`arXiv:2612.11526`](https://arxiv.org/abs/2612.11526) (`cs.CL`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_corag_graph_distortion_retrieval.py`](./verify_corag_graph_distortion_retrieval.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CoragGraphDistortionRetrieval.lean`](./lean/CoragGraphDistortionRetrieval.lean)

## Verified Core Results
1. **Filtered Node Support Set Algebra (`corag_aaai.tex`):** Verifies structural soundness of $P_{n,i} = \{p_{n,j,i} \mid p_{n,j,i} \ne \varnothing\}$ and $B = \{b_{n,i} \mid P_{n,i} \ne \varnothing\}$, ensuring filtered retrieval cardinality $|B| \le N_{\mathrm{nodes}}$ and every retained index exposes non-empty reasoning paths.
2. **Dual-Encoder Unit Cosine Similarity Bounds:** Exact rational verification across Pythagorean $S^{d-1}$ unit embeddings guaranteeing $-1 \le \cos(z^q, z_{n,a}) \le 1$ and exact argmax invariance under positive query scaling.
