# Sweep #2659 — SQL2SQLBench: A Benchmark for Database Dialect Translation: Constructive Lean 4 Universal dialect-translation accuracy separation proving semantic equivalence (`sem <= syn <= tot`) never exceeds syntactic validity and strictly lags whenever syntactically-valid wrong queries (`sem < syn`) exist (`arXiv:2612.00785`)

- **Date (UTC):** 2026-12-04T02:34:26Z
- **Original author(s):** Yuyang Gao, Zhaoyan Sun, Guoliang Li ([arXiv:2612.00785](https://arxiv.org/abs/2612.00785))
- **Contribution:** `contributions/2026-12-03_sql2sql-sem-equiv-lean` (#2584)
- **Verification:** Python `0/0/0` (`d6b0f272f7b5cfc4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal dialect-translation accuracy separation proving semantic equivalence (`sem <= syn <= tot`) never exceeds syntactic validity and strictly lags whenever syntactically-valid wrong queries (`sem < syn`) exist (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SQL2SQLBench Semantic Equivalence vs Syntactic Validity Dominance) (`0/0/0`):** exact arithmetic audit (`d6b0f272f7b5cfc4`).
