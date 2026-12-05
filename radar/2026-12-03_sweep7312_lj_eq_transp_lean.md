# Sweep #7312 — Transport coefficients from equilibrium thermodynamics: a unified formulation tested on the Lennard-Jones fluid: Constructive Lean 4 Universal Viscosity Decomposition proving Lennard-Jones total transport viscosity `vTot` decomposed into ideal-gas kinetic part `vKin` and dense-fluid potential-interaction part `1 <= vPot` (`vKin + vPot = vTot`) satisfies `vKin < vTot` and `vTot - vKin = vPot`. (`arXiv:2611.37606`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** M. Hoyuelos ([arXiv:2611.37606](https://arxiv.org/abs/2611.37606))
- **Contribution:** `contributions/2026-12-04_lj-eq-transp-lean` (#7050)
- **Verification:** Python `0/0/0` (`eab0aa0e71bf1ce7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Viscosity Decomposition proving Lennard-Jones total transport viscosity `vTot` decomposed into ideal-gas kinetic part `vKin` and dense-fluid potential-interaction part `1 <= vPot` (`vKin + vPot = vTot`) satisfies `vKin < vTot` and `vTot - vKin = vPot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Lennard-Jones Fluid Equilibrium-Thermodynamic Shear-Viscosity Kinetic-Potential Split) (`0/0/0`):** exact arithmetic audit (`eab0aa0e71bf1ce7`).
