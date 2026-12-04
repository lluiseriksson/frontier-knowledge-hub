# Schema-Mem: Structured and Evolving Memory for Long-term Conversational Knowledge: Constructive Lean 4 Universal structured-slot deduplication bound proving in-place schema memory stores strictly fewer entries than flat turn logs (`u < u + dup`) whenever redundant updates `dup > 0` occur

- **Original Paper:** Jiajun Zhu, Kai Zhang, Meikai Bao, Ye Liu, Yalong He, Renyu Zhu, [arXiv:2612.03541](https://arxiv.org/abs/2612.03541)
- **Date (UTC):** 2026-12-04T02:34:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21b5f85b91b8d53b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_schemamem_dedup.py`](src/verify_schemamem_dedup.py), [`lean/SchemamemDedup.lean`](lean/SchemamemDedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiajun Zhu, Kai Zhang, Meikai Bao, Ye Liu, Yalong He, Renyu Zhu ([arXiv:2612.03541](https://arxiv.org/abs/2612.03541), *Schema-Mem: Structured and Evolving Memory for Long-term Conversational Knowledge*) study Schema-Mem: Structured and Evolving Memory for Long-term Conversational Knowledge.

## Our Verified Contribution

1. **Universal structured-slot deduplication bound proving in-place schema memory stores strictly fewer entries than flat turn logs (`u < u + dup`) whenever redundant updates `dup > 0` occur (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Schema-Mem Structured Conversational Memory Deduplication Bound) (Python `0/0/0`, `21b5f85b91b8d53b`):** exact-Q/integer verification.
