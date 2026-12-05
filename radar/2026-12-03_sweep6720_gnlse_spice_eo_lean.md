# Sweep #6720 — Time-Domain GNLSE Compact Modeling in SPICE for Electro-Optical Co-Simulation: Constructive Lean 4 Universal Co-Simulation Netlist Conservation proving combining `elec` electrical SPICE nodes with `1 <= opt` GNLSE optical subcircuit nodes (`elec + opt = tot`) yields `elec < tot` and exact optical node count `tot - elec = opt`. (`arXiv:2611.40881`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Pujun Su, Borong Gu, Xin Huang et al. ([arXiv:2611.40881](https://arxiv.org/abs/2611.40881))
- **Contribution:** `contributions/2026-12-04_gnlse-spice-eo-lean` (#6459)
- **Verification:** Python `0/0/0` (`674e7a45dca630fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Co-Simulation Netlist Conservation proving combining `elec` electrical SPICE nodes with `1 <= opt` GNLSE optical subcircuit nodes (`elec + opt = tot`) yields `elec < tot` and exact optical node count `tot - elec = opt`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SPICE Electro-Optical GNLSE Co-Simulation Netlist Partition Identity) (`0/0/0`):** exact arithmetic audit (`674e7a45dca630fe`).
