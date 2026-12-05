# Sweep #6263 — Self-diffusion in CO$_2$ as a quality criterion for molecular dynamics trajectories: Constructive Lean 4 Universal MD-vs-Experiment Diffusivity Metric proving simulated and reference CO2 self-diffusion coefficients `(dExp, dMD)` obey `min dExp dMD + Int.natAbs ((dMD : Int) - (dExp : Int)) = max dExp dMD`, achieving zero trajectory error iff `dExp = dMD`. (`arXiv:2612.04620`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** E. Araujo-Gutiérrez, L. Rincón, S. Gravelle ([arXiv:2612.04620](https://arxiv.org/abs/2612.04620))
- **Contribution:** `contributions/2026-12-04_co2-selfdiff-md-lean` (#6050)
- **Verification:** Python `0/0/0` (`42027c9a1c25dc5c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal MD-vs-Experiment Diffusivity Metric proving simulated and reference CO2 self-diffusion coefficients `(dExp, dMD)` obey `min dExp dMD + Int.natAbs ((dMD : Int) - (dExp : Int)) = max dExp dMD`, achieving zero trajectory error iff `dExp = dMD`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CO2 Self-Diffusion Molecular-Dynamics Trajectory Quality Spread) (`0/0/0`):** exact arithmetic audit (`42027c9a1c25dc5c`).
