# Sweep #5637 — Randomized Incremental Tensor Train Decomposition with Applications to Dynamic Mode Decomposition: Constructive Lean 4 Universal 3-Way Tensor-Train Storage Savings proving whenever TT-rank obeys `r * r + 2 * r < n * n` (`1 <= n`), 3-core TT storage `n * r + n * r * r + n * r` is strictly smaller than full dense tensor size `n * (n * n)` (`arXiv:2612.06048`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Mariana Martínez Aguilar, Hussam Al Daas, Laura Grigori ([arXiv:2612.06048](https://arxiv.org/abs/2612.06048))
- **Contribution:** `contributions/2026-12-04_rand-inc-tt-dmd-lean` (#5473)
- **Verification:** Python `0/0/0` (`11a523fcc866f66b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3-Way Tensor-Train Storage Savings proving whenever TT-rank obeys `r * r + 2 * r < n * n` (`1 <= n`), 3-core TT storage `n * r + n * r * r + n * r` is strictly smaller than full dense tensor size `n * (n * n)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Randomized Incremental Tensor-Train 3-Way Storage Compression Bound) (`0/0/0`):** exact arithmetic audit (`11a523fcc866f66b`).
