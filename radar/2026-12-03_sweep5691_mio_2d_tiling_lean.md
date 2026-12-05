# Sweep #5691 — A Mixed-Integer Optimization Approach for Finite 2D Tiling Problems: Constructive Lean 4 Universal 2D-Tiling Area Divisibility proving if `k` congruent tiles of area `a >= 1` exactly partition an `m x n` rectangle (`k * a = m * n`), then tile area divides board area with zero remainder `(m * n) % a = 0` and exact tile count `(m * n) / a = k` (`arXiv:2612.06175`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Yossi Daniel, Hillel Kugler ([arXiv:2612.06175](https://arxiv.org/abs/2612.06175))
- **Contribution:** `contributions/2026-12-04_mio-2d-tiling-lean` (#5515)
- **Verification:** Python `0/0/0` (`3c8ef389f091adde`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 2D-Tiling Area Divisibility proving if `k` congruent tiles of area `a >= 1` exactly partition an `m x n` rectangle (`k * a = m * n`), then tile area divides board area with zero remainder `(m * n) % a = 0` and exact tile count `(m * n) / a = k` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Finite 2D Polyomino Tiling Necessary Area-Divisibility Condition) (`0/0/0`):** exact arithmetic audit (`3c8ef389f091adde`).
