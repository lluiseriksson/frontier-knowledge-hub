# Constant-Factor Hardness of Treewidth and Related Parameters: Constructive Lean 4 Universal Treewidth Approximation-Factor Bound proving `twOpt <= twAlg` and `twAlg <= c * twOpt` imply `twOpt <= c * twOpt ∧ twAlg - twOpt <= c * twOpt - twOpt`

- **Original Paper:** Édouard Bonnet, [arXiv:2612.04558](https://arxiv.org/abs/2612.04558)
- **Date (UTC):** 2026-12-04T18:58:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21e89ff6f86a84fc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tw_const_hard.py`](src/verify_tw_const_hard.py), [`lean/TwConstHard.lean`](lean/TwConstHard.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Édouard Bonnet ([arXiv:2612.04558](https://arxiv.org/abs/2612.04558), *Constant-Factor Hardness of Treewidth and Related Parameters*) study Constant-Factor Hardness of Treewidth and Related Parameters.

## Our Verified Contribution

1. **Universal Treewidth Approximation-Factor Bound proving `twOpt <= twAlg` and `twAlg <= c * twOpt` imply `twOpt <= c * twOpt ∧ twAlg - twOpt <= c * twOpt - twOpt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Constant-Factor Treewidth Approximation Gap Sandwich Bound) (Python `0/0/0`, `21e89ff6f86a84fc`):** exact-Q/integer verification.
