# Sweep #7348 — Machine-learned electron densities for self-consistent field calculations in plane-wave Kohn-Sham density functional theory: Constructive Lean 4 Universal SCF Acceleration proving ML-initialized Kohn-Sham SCF iterations `1 <= nMl` strictly fewer than atomic-superposition baseline iterations `nStd` (`nMl < nStd`) saves `nStd - nMl` diagonalization steps with `1 ≤ nStd - nMl`, `nStd - nMl < nStd`, and `(nStd - nMl) + nMl = nStd`. (`arXiv:2611.36958`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Zakaria Elabid, Thomas D. Kühne, Attila Cangi ([arXiv:2611.36958](https://arxiv.org/abs/2611.36958))
- **Contribution:** `contributions/2026-12-04_ml-edens-pw-dft-lean` (#7086)
- **Verification:** Python `0/0/0` (`1953a37b21150eae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal SCF Acceleration proving ML-initialized Kohn-Sham SCF iterations `1 <= nMl` strictly fewer than atomic-superposition baseline iterations `nStd` (`nMl < nStd`) saves `nStd - nMl` diagonalization steps with `1 ≤ nStd - nMl`, `nStd - nMl < nStd`, and `(nStd - nMl) + nMl = nStd`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Machine-Learned Electron-Density Plane-Wave KS-DFT SCF-Iteration Reduction) (`0/0/0`):** exact arithmetic audit (`1953a37b21150eae`).
