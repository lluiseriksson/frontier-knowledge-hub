# Retrieval Fairness vs. Generation Fairness: An Analysis with Fair Ranking Data from NTCIR and TREC: Constructive Lean 4 Universal two-stage RAG disparity theorem proving equal retrieval exposure (`r1 = r2 > 0`) under unequal citation rates (`c2 < c1`) produces strictly positive generation disparity (`r1 * c2 < r1 * c1`)

- **Original Paper:** Hanpei Fang, Sijie Tao, Tetsuya Sakai, [arXiv:2612.01339](https://arxiv.org/abs/2612.01339)
- **Date (UTC):** 2026-12-04T02:34:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27ac7b83f6f0f488`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rag_fairness_gap.py`](src/verify_rag_fairness_gap.py), [`lean/RagFairnessGap.lean`](lean/RagFairnessGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanpei Fang, Sijie Tao, Tetsuya Sakai ([arXiv:2612.01339](https://arxiv.org/abs/2612.01339), *Retrieval Fairness vs. Generation Fairness: An Analysis with Fair Ranking Data from NTCIR and TREC*) study Retrieval Fairness vs. Generation Fairness: An Analysis with Fair Ranking Data from NTCIR and TREC.

## Our Verified Contribution

1. **Universal two-stage RAG disparity theorem proving equal retrieval exposure (`r1 = r2 > 0`) under unequal citation rates (`c2 < c1`) produces strictly positive generation disparity (`r1 * c2 < r1 * c1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Retrieval Fairness vs Generation Fairness Divergence Bound) (Python `0/0/0`, `27ac7b83f6f0f488`):** exact-Q/integer verification.
