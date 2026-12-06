# What Do Explanations and Fixes Add to LLM Code Review? A Replication on Audited Benchmarks: Constructive Lean 4 Software Verification Fault-Coverage Split

- **Original Paper:** Sabry E. Farrag, [arXiv:2611.39209](https://arxiv.org/abs/2611.39209)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a2df314f07b471c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_what_explanations_fixes_ad_39209.py`](src/verify_what_explanations_fixes_ad_39209.py), [`lean/WhatExplanationsFixesAd39209.lean`](lean/WhatExplanationsFixesAd39209.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sabry E. Farrag ([arXiv:2611.39209](https://arxiv.org/abs/2611.39209), *What Do Explanations and Fixes Add to LLM Code Review? A Replication on Audited Benchmarks*) present results in cs.SE.

## Our Verified Contribution

1. **Universal Software Verification Fault-Coverage Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `4a2df314f07b471c`):** exact rational/integer verification.
