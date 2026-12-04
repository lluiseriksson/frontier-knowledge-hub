# Sweep #5382 — Unified Open-Source Framework for Macroscopic Traffic Flow Modelling on Highway Networks: Constructive Lean 4 Universal Two-Cell Highway Conservation proving transferring `f12` vehicles from upstream cell `n1` to downstream cell `n2` with external inflow `qIn` and exit `qOut` (`n1' + f12 = n1 + qIn`, `n2' + qOut = n2 + f12`) conserves total corridor vehicles `n1' + n2' + qOut = n1 + n2 + qIn` (`arXiv:2612.05510`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Julius Schlapbach, Michail A. Makridis, Anastasios Kouvelas ([arXiv:2612.05510](https://arxiv.org/abs/2612.05510))
- **Contribution:** `contributions/2026-12-04_macro-hwy-flow-lean` (#5218)
- **Verification:** Python `0/0/0` (`5645ab3a382b66cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Cell Highway Conservation proving transferring `f12` vehicles from upstream cell `n1` to downstream cell `n2` with external inflow `qIn` and exit `qOut` (`n1' + f12 = n1 + qIn`, `n2' + qOut = n2 + f12`) conserves total corridor vehicles `n1' + n2' + qOut = n1 + n2 + qIn` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Macroscopic Highway Cell-Transmission-Model Two-Cell Vehicle Conservation) (`0/0/0`):** exact arithmetic audit (`5645ab3a382b66cf`).
