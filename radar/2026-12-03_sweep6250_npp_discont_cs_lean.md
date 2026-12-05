# Sweep #6250 — A conservative scheme for the Nernst-Planck-Poisson equations with discontinuous coefficients for describing terminal processes in excitable cells: Constructive Lean 4 Universal Two-Cell Finite-Volume Ion Conservation proving transferring flux `j <= cL` from left cell `cL` to right cell `cR` across a discontinuous membrane interface strictly conserves total ionic inventory `(cL - j) + (cR + j) = cL + cR`. (`arXiv:2612.06250`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Andrey Zakharov ([arXiv:2612.06250](https://arxiv.org/abs/2612.06250))
- **Contribution:** `contributions/2026-12-04_npp-discont-cs-lean` (#6037)
- **Verification:** Python `0/0/0` (`615456225f29235d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Cell Finite-Volume Ion Conservation proving transferring flux `j <= cL` from left cell `cL` to right cell `cR` across a discontinuous membrane interface strictly conserves total ionic inventory `(cL - j) + (cR + j) = cL + cR`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Conservative Discontinuous-Coefficient Nernst-Planck-Poisson Ion Flux Balance) (`0/0/0`):** exact arithmetic audit (`615456225f29235d`).
