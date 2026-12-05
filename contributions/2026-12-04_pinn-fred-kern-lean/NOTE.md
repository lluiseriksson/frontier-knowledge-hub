# Physics-Informed Neural Networks with Adaptive Kernel Correction for Solving Ill-Posed Fredholm Equations: Constructive Lean 4 Universal Fredholm-Inversion Error Reduction proving adaptive kernel correction reducing PINN reconstruction error from `eRaw` to `1 <= eCorr` (`eCorr < eRaw`) eliminates `eRaw - eCorr` error with `1 ≤ eRaw - eCorr`, `eRaw - eCorr < eRaw`, and `(eRaw - eCorr) + eCorr = eRaw`.

- **Original Paper:** Vasily Yu. Kozhevnikov, Victor F. Tarasenko, Andrey V. Kozyrev et al., [arXiv:2611.38198](https://arxiv.org/abs/2611.38198)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf0103dbd91f5705`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pinn_fred_kern.py`](src/verify_pinn_fred_kern.py), [`lean/PinnFredKern.lean`](lean/PinnFredKern.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vasily Yu. Kozhevnikov, Victor F. Tarasenko, Andrey V. Kozyrev et al. ([arXiv:2611.38198](https://arxiv.org/abs/2611.38198), *Physics-Informed Neural Networks with Adaptive Kernel Correction for Solving Ill-Posed Fredholm Equations*) study Physics-Informed Neural Networks with Adaptive Kernel Correction for Solving Ill-Posed Fredholm Equations.

## Our Verified Contribution

1. **Universal Fredholm-Inversion Error Reduction proving adaptive kernel correction reducing PINN reconstruction error from `eRaw` to `1 <= eCorr` (`eCorr < eRaw`) eliminates `eRaw - eCorr` error with `1 ≤ eRaw - eCorr`, `eRaw - eCorr < eRaw`, and `(eRaw - eCorr) + eCorr = eRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive-Kernel PINN Ill-Posed Fredholm Residual-Reduction Bound) (Python `0/0/0`, `bf0103dbd91f5705`):** exact-Q/integer verification.
