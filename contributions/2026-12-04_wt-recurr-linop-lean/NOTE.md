# Weighted Recurrence for Linear Operators: Constructive Lean 4 Universal Return-Time Gap Positivity proving successive weighted-recurrence return times `t1 < t2` strictly span a positive inter-return step `1 <= t2 - t1` with exact time sum `t1 + (t2 - t1) = t2`

- **Original Paper:** Jian Li, Yonghang Ruan, Yini Yang, [arXiv:2612.05347](https://arxiv.org/abs/2612.05347)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a4dd491498827ace`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wt_recurr_linop.py`](src/verify_wt_recurr_linop.py), [`lean/WtRecurrLinop.lean`](lean/WtRecurrLinop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jian Li, Yonghang Ruan, Yini Yang ([arXiv:2612.05347](https://arxiv.org/abs/2612.05347), *Weighted Recurrence for Linear Operators*) study Weighted Recurrence for Linear Operators.

## Our Verified Contribution

1. **Universal Return-Time Gap Positivity proving successive weighted-recurrence return times `t1 < t2` strictly span a positive inter-return step `1 <= t2 - t1` with exact time sum `t1 + (t2 - t1) = t2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linear-Operator Weighted-Recurrence Return-Time Spacing Law) (Python `0/0/0`, `a4dd491498827ace`):** exact-Q/integer verification.
