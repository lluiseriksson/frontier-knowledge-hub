# Sweep #2728 — Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking: Constructive Lean 4 Universal two-stage reranking dominance proving bi-encoder retrieval + top-`k` VLM reranking (`n*cBi + k*cVlm`) beats full-corpus VLM scoring (`n*cVlm`) IFF `n*cBi < (n - k)*cVlm` (for `k <= n`) (`arXiv:2612.03476`)

- **Date (UTC):** 2026-12-04T02:34:39Z
- **Original author(s):** Damianos Galanopoulos, Andreas Goulas, Vasileios Mezaris ([arXiv:2612.03476](https://arxiv.org/abs/2612.03476))
- **Contribution:** `contributions/2026-12-03_newsimg-rerank-cost-lean` (#2653)
- **Verification:** Python `0/0/0` (`10acab68673533db`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal two-stage reranking dominance proving bi-encoder retrieval + top-`k` VLM reranking (`n*cBi + k*cVlm`) beats full-corpus VLM scoring (`n*cVlm`) IFF `n*cBi < (n - k)*cVlm` (for `k <= n`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Cross-Modal News Image Retrieve-Then-Rerank Compute Dominance) (`0/0/0`):** exact arithmetic audit (`10acab68673533db`).
