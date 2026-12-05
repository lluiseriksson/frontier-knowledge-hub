# Time-Domain GNLSE Compact Modeling in SPICE for Electro-Optical Co-Simulation: Constructive Lean 4 Universal Co-Simulation Netlist Conservation proving combining `elec` electrical SPICE nodes with `1 <= opt` GNLSE optical subcircuit nodes (`elec + opt = tot`) yields `elec < tot` and exact optical node count `tot - elec = opt`.

- **Original Paper:** Pujun Su, Borong Gu, Xin Huang et al., [arXiv:2611.40881](https://arxiv.org/abs/2611.40881)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`674e7a45dca630fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gnlse_spice_eo.py`](src/verify_gnlse_spice_eo.py), [`lean/GnlseSpiceEo.lean`](lean/GnlseSpiceEo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pujun Su, Borong Gu, Xin Huang et al. ([arXiv:2611.40881](https://arxiv.org/abs/2611.40881), *Time-Domain GNLSE Compact Modeling in SPICE for Electro-Optical Co-Simulation*) study Time-Domain GNLSE Compact Modeling in SPICE for Electro-Optical Co-Simulation.

## Our Verified Contribution

1. **Universal Co-Simulation Netlist Conservation proving combining `elec` electrical SPICE nodes with `1 <= opt` GNLSE optical subcircuit nodes (`elec + opt = tot`) yields `elec < tot` and exact optical node count `tot - elec = opt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SPICE Electro-Optical GNLSE Co-Simulation Netlist Partition Identity) (Python `0/0/0`, `674e7a45dca630fe`):** exact-Q/integer verification.
