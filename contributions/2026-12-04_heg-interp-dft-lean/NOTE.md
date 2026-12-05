# A New Analytic Interpolation Ansatz for the Homogeneous Electron Gas and its Consequences for Non-Empirical Density Functionals: Constructive Lean 4 Universal Density-Limit Bracket proving an interpolated correlation energy `eHi <= eMid <= eLo` between high-density and low-density limits satisfies `eHi <= eLo` and exact partition `(eMid - eHi) + (eLo - eMid) = eLo - eHi`.

- **Original Paper:** Andreas Riedmiller, Johannes Neugebauer, [arXiv:2612.06053](https://arxiv.org/abs/2612.06053)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6f18475d42755c0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_heg_interp_dft.py`](src/verify_heg_interp_dft.py), [`lean/HegInterpDft.lean`](lean/HegInterpDft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andreas Riedmiller, Johannes Neugebauer ([arXiv:2612.06053](https://arxiv.org/abs/2612.06053), *A New Analytic Interpolation Ansatz for the Homogeneous Electron Gas and its Consequences for Non-Empirical Density Functionals*) study A New Analytic Interpolation Ansatz for the Homogeneous Electron Gas and its Consequences for Non-Empirical Density Functionals.

## Our Verified Contribution

1. **Universal Density-Limit Bracket proving an interpolated correlation energy `eHi <= eMid <= eLo` between high-density and low-density limits satisfies `eHi <= eLo` and exact partition `(eMid - eHi) + (eLo - eMid) = eLo - eHi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Homogeneous Electron Gas High/Low-Density Interpolation Bracket) (Python `0/0/0`, `d6f18475d42755c0`):** exact-Q/integer verification.
