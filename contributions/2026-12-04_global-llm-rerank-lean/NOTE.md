# Beyond Pointwise: Learning Global Ranking Preferences for Efficient LLM Reranking: Constructive Lean 4 Universal ordered-pair reranking recurrence proving inserting one candidate document into a `k`-document ranking list (`1 <= k`) adds `2 * k` ordered comparisons (`k * (k - 1) + 2 * k = (k + 1) * k`)

- **Original Paper:** Lei Huang, Jingrong Xie, Peiying Wang, Jiawei Li, Xianglong Zhai, [arXiv:2612.02056](https://arxiv.org/abs/2612.02056)
- **Date (UTC):** 2026-12-04T09:44:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b833d42fa12e2354`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_global_llm_rerank.py`](src/verify_global_llm_rerank.py), [`lean/GlobalLlmRerank.lean`](lean/GlobalLlmRerank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lei Huang, Jingrong Xie, Peiying Wang, Jiawei Li, Xianglong Zhai ([arXiv:2612.02056](https://arxiv.org/abs/2612.02056), *Beyond Pointwise: Learning Global Ranking Preferences for Efficient LLM Reranking*) study Beyond Pointwise: Learning Global Ranking Preferences for Efficient LLM Reranking.

## Our Verified Contribution

1. **Universal ordered-pair reranking recurrence proving inserting one candidate document into a `k`-document ranking list (`1 <= k`) adds `2 * k` ordered comparisons (`k * (k - 1) + 2 * k = (k + 1) * k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Global-Preference LLM Reranking Pairwise-Comparison Increment Identity) (Python `0/0/0`, `b833d42fa12e2354`):** exact-Q/integer verification.
