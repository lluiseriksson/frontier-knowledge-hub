# Non-negative DAG Learning from Streaming Data: Constructive Lean 4 Universal DAG Streaming Edge-Growth Bound proving adding `1 <= d` directed edges within acyclic capacity `e + d <= cap` strictly increases active edge count `e < e + d` while reducing remaining DAG slack `cap - (e + d) < cap - e`

- **Original Paper:** Samuel Rey, Madeline Navarro, Gonzalo Mateos, Santiago Segarra, [arXiv:2612.05287](https://arxiv.org/abs/2612.05287)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80aaafbcd15a7104`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonneg_dag_stream.py`](src/verify_nonneg_dag_stream.py), [`lean/NonnegDagStream.lean`](lean/NonnegDagStream.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samuel Rey, Madeline Navarro, Gonzalo Mateos, Santiago Segarra ([arXiv:2612.05287](https://arxiv.org/abs/2612.05287), *Non-negative DAG Learning from Streaming Data*) study Non-negative DAG Learning from Streaming Data.

## Our Verified Contribution

1. **Universal DAG Streaming Edge-Growth Bound proving adding `1 <= d` directed edges within acyclic capacity `e + d <= cap` strictly increases active edge count `e < e + d` while reducing remaining DAG slack `cap - (e + d) < cap - e` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Streaming Non-Negative DAG Edge-Capacity Conservation Law) (Python `0/0/0`, `80aaafbcd15a7104`):** exact-Q/integer verification.
