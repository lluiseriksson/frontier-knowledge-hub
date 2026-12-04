# Evaluating Sparse, Dense, and Hybrid Retrieval-Augmented Generation for Sinhala Question Answering: Constructive Lean 4 Universal hybrid-retrieval gain bound proving fusing sparse BM25 hits with at least one complementary dense retrieval hit (`1 <= rExtra`) strictly increases top-K recall (`rSp < rSp + rExtra`)

- **Original Paper:** Aneegha Thithiesha Mahabaduge, Nisansa de Silva, [arXiv:2612.01982](https://arxiv.org/abs/2612.01982)
- **Date (UTC):** 2026-12-04T09:44:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5bc255e274c51c03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sinhala_hybrid_rag.py`](src/verify_sinhala_hybrid_rag.py), [`lean/SinhalaHybridRag.lean`](lean/SinhalaHybridRag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aneegha Thithiesha Mahabaduge, Nisansa de Silva ([arXiv:2612.01982](https://arxiv.org/abs/2612.01982), *Evaluating Sparse, Dense, and Hybrid Retrieval-Augmented Generation for Sinhala Question Answering*) study Evaluating Sparse, Dense, and Hybrid Retrieval-Augmented Generation for Sinhala Question Answering.

## Our Verified Contribution

1. **Universal hybrid-retrieval gain bound proving fusing sparse BM25 hits with at least one complementary dense retrieval hit (`1 <= rExtra`) strictly increases top-K recall (`rSp < rSp + rExtra`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sinhala-QA Hybrid Sparse-Plus-Dense RAG Recall-Expansion Law) (Python `0/0/0`, `5bc255e274c51c03`):** exact-Q/integer verification.
