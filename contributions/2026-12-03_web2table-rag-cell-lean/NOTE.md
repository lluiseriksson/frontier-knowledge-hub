# Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion: Constructive Lean 4 Universal cell-completion ordering proving overall table recall (`fOk / n`) never exceeds either cell precision (`fOk / f`) or table coverage (`f / n`) whenever `fOk <= f <= n`

- **Original Paper:** Thu-Huong Vu, Christian Bizer, [arXiv:2612.03623](https://arxiv.org/abs/2612.03623)
- **Date (UTC):** 2026-12-04T02:34:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2cc45ee4cacb74d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_web2table_rag_cell.py`](src/verify_web2table_rag_cell.py), [`lean/Web2tableRagCell.lean`](lean/Web2tableRagCell.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thu-Huong Vu, Christian Bizer ([arXiv:2612.03623](https://arxiv.org/abs/2612.03623), *Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion*) study Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion.

## Our Verified Contribution

1. **Universal cell-completion ordering proving overall table recall (`fOk / n`) never exceeds either cell precision (`fOk / f`) or table coverage (`f / n`) whenever `fOk <= f <= n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Web-to-Table RAG Precision-Coverage-Recall Exact Ordering Bound) (Python `0/0/0`, `2cc45ee4cacb74d1`):** exact-Q/integer verification.
