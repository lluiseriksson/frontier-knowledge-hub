# Sweep #4809 — GridKit: Practical Modeling of Large Power Systems for Adaptive Time Step Integration: Constructive Lean 4 Universal Adaptive-Step Solver Savings proving positive skipped stiff sub-steps `saved >= 1` under `nAdapt + saved = nFixed` enforces `nAdapt < nFixed` (`arXiv:2612.04603`)

- **Date (UTC):** 2026-12-04T18:58:39Z
- **Original author(s):** Luke Lowery, Bart Szymanowski, Jongoh Baek, Nicholson Koukpaizan, Kaleb Brunhoeber, Philip Fackler, Adam Birchfield, Slaven Peles ([arXiv:2612.04603](https://arxiv.org/abs/2612.04603))
- **Contribution:** `contributions/2026-12-04_gridkit-pwr-ts-lean` (#4663)
- **Verification:** Python `0/0/0` (`f76f710f47bdd3fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Adaptive-Step Solver Savings proving positive skipped stiff sub-steps `saved >= 1` under `nAdapt + saved = nFixed` enforces `nAdapt < nFixed` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GridKit Adaptive Time-Step Power-System Integration Step Savings) (`0/0/0`):** exact arithmetic audit (`f76f710f47bdd3fd`).
