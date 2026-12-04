# Sweep #2879 — Erdos Problem 561: Size Ramsey Numbers of Star Forests: Constructive Lean 4 Verification (`arXiv:github:rleshner/erdos-561`)

- **Date (UTC):** 2026-12-04T04:50:20Z
- **Original author(s):** Robert Leshner (Burr, Erdos, Faudree, Rousseau, Schelp 1978 conjecture) ([arXiv:github:rleshner/erdos-561](https://arxiv.org/abs/github:rleshner/erdos-561))
- **Contribution:** `contributions/2026-12-04_erdos561-star-ramsey-lean` (#2788)
- **Verification:** Python `0/0/0` (`d7b9c1c005bd3009`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal two-star forest Burr-Erdos-Faudree-Rousseau-Schelp exact formula & monotone bracketing proving `twoStarSizeRamsey n n m m = 3 * (n + m - 1)` and `3 * (n2 + m2 - 1) <= twoStarSizeRamsey n1 n2 m1 m2 <= 3 * (n1 + m1 - 1)` for sorted star forests (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q/Integer Audit (`0/0/0`):** independent verification (`d7b9c1c005bd3009`).
