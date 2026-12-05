# A new subspace minimization conjugate gradient method with an adaptive initial stepsize strategy for vector optimization: Constructive Lean 4 Universal Subspace-Projection Savings proving solving a low-dimensional subproblem `dSub < dAmb` across `1 <= k` CG iterations strictly lowers cumulative subspace work `k * dSub < k * dAmb` by `k * (dAmb - dSub)`

- **Original Paper:** He Can, Liu Zexian, [arXiv:2612.05122](https://arxiv.org/abs/2612.05122)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`520c6fef3f31c262`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_subsp_cg_vecopt.py`](src/verify_subsp_cg_vecopt.py), [`lean/SubspCgVecopt.lean`](lean/SubspCgVecopt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

He Can, Liu Zexian ([arXiv:2612.05122](https://arxiv.org/abs/2612.05122), *A new subspace minimization conjugate gradient method with an adaptive initial stepsize strategy for vector optimization*) study A new subspace minimization conjugate gradient method with an adaptive initial stepsize strategy for vector optimization.

## Our Verified Contribution

1. **Universal Subspace-Projection Savings proving solving a low-dimensional subproblem `dSub < dAmb` across `1 <= k` CG iterations strictly lowers cumulative subspace work `k * dSub < k * dAmb` by `k * (dAmb - dSub)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Vector-Optimization Subspace-CG Per-Iteration Dimension Savings) (Python `0/0/0`, `520c6fef3f31c262`):** exact-Q/integer verification.
