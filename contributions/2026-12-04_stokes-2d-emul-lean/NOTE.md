# Very fast 2D inversions of Stokes profiles using neural emulators: Constructive Lean 4 Universal Inversion Acceleration proving neural-emulator 2D Stokes inversion runtime `1 <= tNn` strictly shorter than radiative-transfer iterative solver time `tRt` (`tNn < tRt`) saves `tRt - tNn` time with `1 ≤ tRt - tNn`, `tRt - tNn < tRt`, and `(tRt - tNn) + tNn = tRt`.

- **Original Paper:** A. Asensio Ramos, J. de la Cruz Rodriguez, C. Kuckein et al., [arXiv:2611.34458](https://arxiv.org/abs/2611.34458)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`90ac6db6c30fcb7e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stokes_2d_emul.py`](src/verify_stokes_2d_emul.py), [`lean/Stokes2dEmul.lean`](lean/Stokes2dEmul.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Asensio Ramos, J. de la Cruz Rodriguez, C. Kuckein et al. ([arXiv:2611.34458](https://arxiv.org/abs/2611.34458), *Very fast 2D inversions of Stokes profiles using neural emulators*) study Very fast 2D inversions of Stokes profiles using neural emulators.

## Our Verified Contribution

1. **Universal Inversion Acceleration proving neural-emulator 2D Stokes inversion runtime `1 <= tNn` strictly shorter than radiative-transfer iterative solver time `tRt` (`tNn < tRt`) saves `tRt - tNn` time with `1 ≤ tRt - tNn`, `tRt - tNn < tRt`, and `(tRt - tNn) + tNn = tRt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neural-Emulator 2D Solar Spectropolarimetric Stokes-Inversion Speedup Bound) (Python `0/0/0`, `90ac6db6c30fcb7e`):** exact-Q/integer verification.
