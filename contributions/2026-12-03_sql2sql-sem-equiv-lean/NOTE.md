# SQL2SQLBench: A Benchmark for Database Dialect Translation: Constructive Lean 4 Universal dialect-translation accuracy separation proving semantic equivalence (`sem <= syn <= tot`) never exceeds syntactic validity and strictly lags whenever syntactically-valid wrong queries (`sem < syn`) exist

- **Original Paper:** Yuyang Gao, Zhaoyan Sun, Guoliang Li, [arXiv:2612.00785](https://arxiv.org/abs/2612.00785)
- **Date (UTC):** 2026-12-04T02:34:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6b0f272f7b5cfc4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sql2sql_sem_equiv.py`](src/verify_sql2sql_sem_equiv.py), [`lean/Sql2sqlSemEquiv.lean`](lean/Sql2sqlSemEquiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuyang Gao, Zhaoyan Sun, Guoliang Li ([arXiv:2612.00785](https://arxiv.org/abs/2612.00785), *SQL2SQLBench: A Benchmark for Database Dialect Translation*) study SQL2SQLBench: A Benchmark for Database Dialect Translation.

## Our Verified Contribution

1. **Universal dialect-translation accuracy separation proving semantic equivalence (`sem <= syn <= tot`) never exceeds syntactic validity and strictly lags whenever syntactically-valid wrong queries (`sem < syn`) exist (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SQL2SQLBench Semantic Equivalence vs Syntactic Validity Dominance) (Python `0/0/0`, `d6b0f272f7b5cfc4`):** exact-Q/integer verification.
