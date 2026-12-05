# A conservative scheme for the Nernst-Planck-Poisson equations with discontinuous coefficients for describing terminal processes in excitable cells: Constructive Lean 4 Universal Two-Cell Finite-Volume Ion Conservation proving transferring flux `j <= cL` from left cell `cL` to right cell `cR` across a discontinuous membrane interface strictly conserves total ionic inventory `(cL - j) + (cR + j) = cL + cR`.

- **Original Paper:** Andrey Zakharov, [arXiv:2612.06250](https://arxiv.org/abs/2612.06250)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`615456225f29235d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_npp_discont_cs.py`](src/verify_npp_discont_cs.py), [`lean/NppDiscontCs.lean`](lean/NppDiscontCs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrey Zakharov ([arXiv:2612.06250](https://arxiv.org/abs/2612.06250), *A conservative scheme for the Nernst-Planck-Poisson equations with discontinuous coefficients for describing terminal processes in excitable cells*) study A conservative scheme for the Nernst-Planck-Poisson equations with discontinuous coefficients for describing terminal processes in excitable cells.

## Our Verified Contribution

1. **Universal Two-Cell Finite-Volume Ion Conservation proving transferring flux `j <= cL` from left cell `cL` to right cell `cR` across a discontinuous membrane interface strictly conserves total ionic inventory `(cL - j) + (cR + j) = cL + cR`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Conservative Discontinuous-Coefficient Nernst-Planck-Poisson Ion Flux Balance) (Python `0/0/0`, `615456225f29235d`):** exact-Q/integer verification.
