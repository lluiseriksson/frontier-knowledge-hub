# Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking: Constructive Lean 4 Universal two-stage reranking dominance proving bi-encoder retrieval + top-`k` VLM reranking (`n*cBi + k*cVlm`) beats full-corpus VLM scoring (`n*cVlm`) IFF `n*cBi < (n - k)*cVlm` (for `k <= n`)

- **Original Paper:** Damianos Galanopoulos, Andreas Goulas, Vasileios Mezaris, [arXiv:2612.03476](https://arxiv.org/abs/2612.03476)
- **Date (UTC):** 2026-12-04T02:34:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10acab68673533db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_newsimg_rerank_cost.py`](src/verify_newsimg_rerank_cost.py), [`lean/NewsimgRerankCost.lean`](lean/NewsimgRerankCost.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Damianos Galanopoulos, Andreas Goulas, Vasileios Mezaris ([arXiv:2612.03476](https://arxiv.org/abs/2612.03476), *Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking*) study Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking.

## Our Verified Contribution

1. **Universal two-stage reranking dominance proving bi-encoder retrieval + top-`k` VLM reranking (`n*cBi + k*cVlm`) beats full-corpus VLM scoring (`n*cVlm`) IFF `n*cBi < (n - k)*cVlm` (for `k <= n`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Modal News Image Retrieve-Then-Rerank Compute Dominance) (Python `0/0/0`, `10acab68673533db`):** exact-Q/integer verification.
