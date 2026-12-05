# Sweep #6938 — Competing magnetism and weakly anisotropic superconductivity in pressurized single-crystal La$_3$Ni$_2$O$_7$: Constructive Lean 4 Universal Pressure-Driven SC Margin proving hydrostatic pressure `pApp` exceeding SDW-suppression critical pressure `1 <= pCrit` (`pCrit < pApp`) yields positive overpressure `1 ≤ pApp - pCrit`, `pApp - pCrit < pApp`, and `(pApp - pCrit) + pCrit = pApp`. (`arXiv:2611.39741`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Hengyuan Zhang, Deyuan Hu, Jun Shu et al. ([arXiv:2611.39741](https://arxiv.org/abs/2611.39741))
- **Contribution:** `contributions/2026-12-04_la3ni2o7-pres-lean` (#6677)
- **Verification:** Python `0/0/0` (`da085e20ae05d3b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Pressure-Driven SC Margin proving hydrostatic pressure `pApp` exceeding SDW-suppression critical pressure `1 <= pCrit` (`pCrit < pApp`) yields positive overpressure `1 ≤ pApp - pCrit`, `pApp - pCrit < pApp`, and `(pApp - pCrit) + pCrit = pApp`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Pressurized La3Ni2O7 Superconducting Dome Overpressure Margin Bound) (`0/0/0`):** exact arithmetic audit (`da085e20ae05d3b8`).
