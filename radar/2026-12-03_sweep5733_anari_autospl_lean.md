# Sweep #5733 — Automatic Data Parallel Rendering using ANARI Auto-Splitting: Constructive Lean 4 Universal Balanced Data-Parallel Speedup proving splitting a scene evenly across `P >= 2` ranks with per-rank work `w >= 1` strictly beats single-rank rendering `w < P * w` with exact offloaded work `(P - 1) * w` (`arXiv:2612.06267`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Stefan Zellmann, Serkan Demirci, Milan Jaros, Andrea Paris, Jefferson Amstutz, Alper Sahistan, Ugur Güdükbay, Valerio Pascucci, Ingo Wald ([arXiv:2612.06267](https://arxiv.org/abs/2612.06267))
- **Contribution:** `contributions/2026-12-04_anari-autospl-lean` (#5557)
- **Verification:** Python `0/0/0` (`f5fc20e7a0b3d195`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Balanced Data-Parallel Speedup proving splitting a scene evenly across `P >= 2` ranks with per-rank work `w >= 1` strictly beats single-rank rendering `w < P * w` with exact offloaded work `(P - 1) * w` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (ANARI Automatic Data-Parallel Rendering Rank-Splitting Load Bound) (`0/0/0`):** exact arithmetic audit (`f5fc20e7a0b3d195`).
