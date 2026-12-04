# Sweep #5074 — Non-Equilibrium Steady State Flow Model: Constructive Lean 4 Universal Stationary-Flux Balance proving that in a non-equilibrium steady state where total probability inflow `jIn1 + jIn2` equals total outflow `jOut1 + jOut2`, net density accumulation vanishes identically `((jIn1 + jIn2 : Int) - (jOut1 + jOut2 : Int)) = 0` (`arXiv:2612.05097`)

- **Date (UTC):** 2026-12-04T19:00:12Z
- **Original author(s):** Zhihao Qian, Huan Wang ([arXiv:2612.05097](https://arxiv.org/abs/2612.05097))
- **Contribution:** `contributions/2026-12-04_ness-flow-mod-lean` (#4928)
- **Verification:** Python `0/0/0` (`6161e7b88d09a2ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Stationary-Flux Balance proving that in a non-equilibrium steady state where total probability inflow `jIn1 + jIn2` equals total outflow `jOut1 + jOut2`, net density accumulation vanishes identically `((jIn1 + jIn2 : Int) - (jOut1 + jOut2 : Int)) = 0` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Non-Equilibrium Steady-State Flow Model Exact Stationary Flux Conservation) (`0/0/0`):** exact arithmetic audit (`6161e7b88d09a2ed`).
