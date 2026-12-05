# Sweep #6714 — Efficient Single-Stage Stellarator Optimization via a Modified Alternating Direction Method of Multipliers: Constructive Lean 4 Universal Single-Stage Stellarator Objective Split proving combining plasma-physics cost `jPhys` and coil-engineering penalty `1 <= jCoil` (`jPhys + jCoil = jTot`) satisfies `jPhys < jTot` and `jTot - jPhys = jCoil`. (`arXiv:2611.40936`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Junzhe Liu, Haotian Chen, Xishuo Wei ([arXiv:2611.40936](https://arxiv.org/abs/2611.40936))
- **Contribution:** `contributions/2026-12-04_stell-admm-opt-lean` (#6453)
- **Verification:** Python `0/0/0` (`250e044e4c4c46dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Single-Stage Stellarator Objective Split proving combining plasma-physics cost `jPhys` and coil-engineering penalty `1 <= jCoil` (`jPhys + jCoil = jTot`) satisfies `jPhys < jTot` and `jTot - jPhys = jCoil`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Single-Stage ADMM Stellarator Objective-Coupling Conservation) (`0/0/0`):** exact arithmetic audit (`250e044e4c4c46dd`).
