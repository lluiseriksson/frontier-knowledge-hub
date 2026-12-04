# Do Causal-Inspired Optimizers Improve Optimization Quality and Consistency? A Negative Result in Software Optimization: Constructive Lean 4 Universal symmetric-spread separation proving two optimizers centered at identical mean `m` (`(m - d1, m + d1)` vs `(m - d2, m + d2)`) tie identically on mean while differing in spread by `2 * (d2 - d1)`

- **Original Paper:** Amirali Rayegan, Lunxiao Li, Tim Menzies, [arXiv:2612.02408](https://arxiv.org/abs/2612.02408)
- **Date (UTC):** 2026-12-04T02:34:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4b8d76da99244e15`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_se_opt_consistency.py`](src/verify_se_opt_consistency.py), [`lean/SeOptConsistency.lean`](lean/SeOptConsistency.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amirali Rayegan, Lunxiao Li, Tim Menzies ([arXiv:2612.02408](https://arxiv.org/abs/2612.02408), *Do Causal-Inspired Optimizers Improve Optimization Quality and Consistency? A Negative Result in Software Optimization*) study Do Causal-Inspired Optimizers Improve Optimization Quality and Consistency? A Negative Result in Software Optimization.

## Our Verified Contribution

1. **Universal symmetric-spread separation proving two optimizers centered at identical mean `m` (`(m - d1, m + d1)` vs `(m - d2, m + d2)`) tie identically on mean while differing in spread by `2 * (d2 - d1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Software Optimization Quality-Consistency Mean-Tie Spread Separation) (Python `0/0/0`, `4b8d76da99244e15`):** exact-Q/integer verification.
