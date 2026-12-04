# ReGenSQL: A Hybrid Query Rewrite Framework with Genetic Improvement and Large Language Models: Constructive Lean 4 Universal Equivalent-Query Speedup Bound proving positive rewrite savings `saved >= 1` under `tRew + saved = tOrig` implies `tRew < tOrig`

- **Original Paper:** Hassan Kandil, Carol Hanna, Justyna Petke, [arXiv:2612.04539](https://arxiv.org/abs/2612.04539)
- **Date (UTC):** 2026-12-04T18:58:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bad0a39e525fb86c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_regensql_rewr.py`](src/verify_regensql_rewr.py), [`lean/RegensqlRewr.lean`](lean/RegensqlRewr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hassan Kandil, Carol Hanna, Justyna Petke ([arXiv:2612.04539](https://arxiv.org/abs/2612.04539), *ReGenSQL: A Hybrid Query Rewrite Framework with Genetic Improvement and Large Language Models*) study ReGenSQL: A Hybrid Query Rewrite Framework with Genetic Improvement and Large Language Models.

## Our Verified Contribution

1. **Universal Equivalent-Query Speedup Bound proving positive rewrite savings `saved >= 1` under `tRew + saved = tOrig` implies `tRew < tOrig` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReGenSQL Hybrid Genetic-LLM Query Rewrite Latency Savings Bound) (Python `0/0/0`, `bad0a39e525fb86c`):** exact-Q/integer verification.
