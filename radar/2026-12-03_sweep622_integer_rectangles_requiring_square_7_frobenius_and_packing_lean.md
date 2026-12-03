# Sweep #622 — Integer Rectangles Requiring a 7x7 Square: Constructive Lean 4 Frobenius {2,3} Strip Decomposition, Packing Bound, 4a+9b=49 Classification & Exhaustive 7x7 Impossibility (`arXiv:2612.02855`)

- **Date (UTC):** 2026-12-03T03:40:22Z
- **Original author(s):** Omer Tal ([arXiv:2612.02855](https://arxiv.org/abs/2612.02855))
- **Contribution:** `contributions/2026-12-03_integer-rectangles-requiring-square-7-frobenius-and-packing-lean` (#606)
- **Verification:** Python `0/0/0` (`2f65bd69db6e2bbe`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Frobenius `{2,3}` Decomposition, `4k <= area` Bound & `4a+9b=49` Classification (Lean 4 `4/4`, `0 Classical.choice`):** proves `m = 2x+3y` for all `m >= 2`, `4k <= sum s_i^2`, exact `(10,1)/(1,5)` area classification, and `(2,5)/(3,4)` side-7 partitions.
  - **Exhaustive Backtracking Tiling Audit (`0/0/0`):** rigorously certifies `7 x 7` impossibility without side-7 and classifies all 21 rectangles in `[7..12]^2`.
