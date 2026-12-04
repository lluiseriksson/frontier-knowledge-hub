# FineCR: A Fine-Grained Benchmark for Evaluating LLMs on Raising Code Review and its Resolution: Constructive Lean 4 Universal code-review closure balance proving resolving `k <= r` raised review comments conserves exact open backlog (`k + (r - k) = r`)

- **Original Paper:** Taufiqul Islam Khan, Shaowei Wang, Haoxiang Zhang, Muhammad Asaduzzaman, [arXiv:2612.01019](https://arxiv.org/abs/2612.01019)
- **Date (UTC):** 2026-12-04T12:05:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c91f4d0b4bd7a3a6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_finecr_review_res.py`](src/verify_finecr_review_res.py), [`lean/FinecrReviewRes.lean`](lean/FinecrReviewRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taufiqul Islam Khan, Shaowei Wang, Haoxiang Zhang, Muhammad Asaduzzaman ([arXiv:2612.01019](https://arxiv.org/abs/2612.01019), *FineCR: A Fine-Grained Benchmark for Evaluating LLMs on Raising Code Review and its Resolution*) study FineCR: A Fine-Grained Benchmark for Evaluating LLMs on Raising Code Review and its Resolution.

## Our Verified Contribution

1. **Universal code-review closure balance proving resolving `k <= r` raised review comments conserves exact open backlog (`k + (r - k) = r`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FineCR Code-Review Raised-vs-Resolved Comment Conservation) (Python `0/0/0`, `c91f4d0b4bd7a3a6`):** exact-Q/integer verification.
