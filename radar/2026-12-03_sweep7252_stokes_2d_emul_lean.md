# Sweep #7252 — Very fast 2D inversions of Stokes profiles using neural emulators: Constructive Lean 4 Universal Inversion Acceleration proving neural-emulator 2D Stokes inversion runtime `1 <= tNn` strictly shorter than radiative-transfer iterative solver time `tRt` (`tNn < tRt`) saves `tRt - tNn` time with `1 ≤ tRt - tNn`, `tRt - tNn < tRt`, and `(tRt - tNn) + tNn = tRt`. (`arXiv:2611.34458`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** A. Asensio Ramos, J. de la Cruz Rodriguez, C. Kuckein et al. ([arXiv:2611.34458](https://arxiv.org/abs/2611.34458))
- **Contribution:** `contributions/2026-12-04_stokes-2d-emul-lean` (#6990)
- **Verification:** Python `0/0/0` (`90ac6db6c30fcb7e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Inversion Acceleration proving neural-emulator 2D Stokes inversion runtime `1 <= tNn` strictly shorter than radiative-transfer iterative solver time `tRt` (`tNn < tRt`) saves `tRt - tNn` time with `1 ≤ tRt - tNn`, `tRt - tNn < tRt`, and `(tRt - tNn) + tNn = tRt`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Neural-Emulator 2D Solar Spectropolarimetric Stokes-Inversion Speedup Bound) (`0/0/0`):** exact arithmetic audit (`90ac6db6c30fcb7e`).
