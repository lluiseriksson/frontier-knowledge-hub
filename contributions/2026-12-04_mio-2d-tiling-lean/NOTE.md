# A Mixed-Integer Optimization Approach for Finite 2D Tiling Problems: Constructive Lean 4 Universal 2D-Tiling Area Divisibility proving if `k` congruent tiles of area `a >= 1` exactly partition an `m x n` rectangle (`k * a = m * n`), then tile area divides board area with zero remainder `(m * n) % a = 0` and exact tile count `(m * n) / a = k`

- **Original Paper:** Yossi Daniel, Hillel Kugler, [arXiv:2612.06175](https://arxiv.org/abs/2612.06175)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c8ef389f091adde`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mio_2d_tiling.py`](src/verify_mio_2d_tiling.py), [`lean/Mio2dTiling.lean`](lean/Mio2dTiling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yossi Daniel, Hillel Kugler ([arXiv:2612.06175](https://arxiv.org/abs/2612.06175), *A Mixed-Integer Optimization Approach for Finite 2D Tiling Problems*) study A Mixed-Integer Optimization Approach for Finite 2D Tiling Problems.

## Our Verified Contribution

1. **Universal 2D-Tiling Area Divisibility proving if `k` congruent tiles of area `a >= 1` exactly partition an `m x n` rectangle (`k * a = m * n`), then tile area divides board area with zero remainder `(m * n) % a = 0` and exact tile count `(m * n) / a = k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Finite 2D Polyomino Tiling Necessary Area-Divisibility Condition) (Python `0/0/0`, `3c8ef389f091adde`):** exact-Q/integer verification.
