# Instinct-Reranker: From Ranking to Decisions in Retrieval: Constructive Lean 4 Universal decision-cutoff reduction proving pruning `1 <= d` low-utility candidates keeps selected evidence strictly below initial retrieval pool (`k < k + d` and `(k + d) - k = d`)

- **Original Paper:** Siqiao Xue, Zexian Zhang, Ning Hu, [arXiv:2612.00868](https://arxiv.org/abs/2612.00868)
- **Date (UTC):** 2026-12-04T12:05:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7982177def35e057`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_instinct_rerank_dec.py`](src/verify_instinct_rerank_dec.py), [`lean/InstinctRerankDec.lean`](lean/InstinctRerankDec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siqiao Xue, Zexian Zhang, Ning Hu ([arXiv:2612.00868](https://arxiv.org/abs/2612.00868), *Instinct-Reranker: From Ranking to Decisions in Retrieval*) study Instinct-Reranker: From Ranking to Decisions in Retrieval.

## Our Verified Contribution

1. **Universal decision-cutoff reduction proving pruning `1 <= d` low-utility candidates keeps selected evidence strictly below initial retrieval pool (`k < k + d` and `(k + d) - k = d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Instinct-Reranker Retrieval-to-Decision Candidate Pruning Bound) (Python `0/0/0`, `7982177def35e057`):** exact-Q/integer verification.
