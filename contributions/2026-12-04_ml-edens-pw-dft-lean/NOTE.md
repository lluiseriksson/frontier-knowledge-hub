# Machine-learned electron densities for self-consistent field calculations in plane-wave Kohn-Sham density functional theory: Constructive Lean 4 Universal SCF Acceleration proving ML-initialized Kohn-Sham SCF iterations `1 <= nMl` strictly fewer than atomic-superposition baseline iterations `nStd` (`nMl < nStd`) saves `nStd - nMl` diagonalization steps with `1 ≤ nStd - nMl`, `nStd - nMl < nStd`, and `(nStd - nMl) + nMl = nStd`.

- **Original Paper:** Zakaria Elabid, Thomas D. Kühne, Attila Cangi, [arXiv:2611.36958](https://arxiv.org/abs/2611.36958)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1953a37b21150eae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ml_edens_pw_dft.py`](src/verify_ml_edens_pw_dft.py), [`lean/MlEdensPwDft.lean`](lean/MlEdensPwDft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zakaria Elabid, Thomas D. Kühne, Attila Cangi ([arXiv:2611.36958](https://arxiv.org/abs/2611.36958), *Machine-learned electron densities for self-consistent field calculations in plane-wave Kohn-Sham density functional theory*) study Machine-learned electron densities for self-consistent field calculations in plane-wave Kohn-Sham density functional theory.

## Our Verified Contribution

1. **Universal SCF Acceleration proving ML-initialized Kohn-Sham SCF iterations `1 <= nMl` strictly fewer than atomic-superposition baseline iterations `nStd` (`nMl < nStd`) saves `nStd - nMl` diagonalization steps with `1 ≤ nStd - nMl`, `nStd - nMl < nStd`, and `(nStd - nMl) + nMl = nStd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Machine-Learned Electron-Density Plane-Wave KS-DFT SCF-Iteration Reduction) (Python `0/0/0`, `1953a37b21150eae`):** exact-Q/integer verification.
