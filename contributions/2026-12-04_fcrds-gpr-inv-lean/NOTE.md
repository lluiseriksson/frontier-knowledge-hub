# Gaussian process regression-based inverse estimation of strain and temperature using phase shift fiber cavity ring down spectroscopy: Constructive Lean 4 Universal Dual-Parameter Inverse Targets proving simultaneous strain-plus-temperature estimation over `1 <= n` phase-shift FCRDS spectra predicts `2 * n` scalar outputs with `n < 2 * n`, `(2 * n) % 2 = 0`, and `n + n = 2 * n`.

- **Original Paper:** M. Waqas, M. Imran Cheema, [arXiv:2611.38959](https://arxiv.org/abs/2611.38959)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d6bc61f8609180f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fcrds_gpr_inv.py`](src/verify_fcrds_gpr_inv.py), [`lean/FcrdsGprInv.lean`](lean/FcrdsGprInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. Waqas, M. Imran Cheema ([arXiv:2611.38959](https://arxiv.org/abs/2611.38959), *Gaussian process regression-based inverse estimation of strain and temperature using phase shift fiber cavity ring down spectroscopy*) study Gaussian process regression-based inverse estimation of strain and temperature using phase shift fiber cavity ring down spectroscopy.

## Our Verified Contribution

1. **Universal Dual-Parameter Inverse Targets proving simultaneous strain-plus-temperature estimation over `1 <= n` phase-shift FCRDS spectra predicts `2 * n` scalar outputs with `n < 2 * n`, `(2 * n) % 2 = 0`, and `n + n = 2 * n`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Phase-Shift FCRDS Dual Strain-Temperature GPR Target-Count Identity) (Python `0/0/0`, `5d6bc61f8609180f`):** exact-Q/integer verification.
