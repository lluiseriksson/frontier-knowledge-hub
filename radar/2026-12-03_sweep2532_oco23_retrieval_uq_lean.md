# Sweep #2532 — Simulation-based uncertainty quantification implementation for the Orbiting Carbon Observatory-2/3 missions: Constructive Lean 4 Universal Rodgers linear retrieval error decomposition proving `d * xHat - d * x = (d - a) * (xa - x) + d * ge` (smoothing bias + noise error) and exact zero-error limit at `a = d, ge = 0` (`arXiv:2612.01404`)

- **Date (UTC):** 2026-12-04T02:34:07Z
- **Original author(s):** Jonathan Hobbs, Amy Braverman, Joaquim Teixeira, Otto Lamminpää, Matthew Shen ([arXiv:2612.01404](https://arxiv.org/abs/2612.01404))
- **Contribution:** `contributions/2026-12-03_oco23-retrieval-uq-lean` (#2457)
- **Verification:** Python `0/0/0` (`a33332e6ea502971`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rodgers linear retrieval error decomposition proving `d * xHat - d * x = (d - a) * (xa - x) + d * ge` (smoothing bias + noise error) and exact zero-error limit at `a = d, ge = 0` (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (OCO-2/3 Remote-Sensing Linear Retrieval Error Decomposition) (`0/0/0`):** exact arithmetic audit (`a33332e6ea502971`).
