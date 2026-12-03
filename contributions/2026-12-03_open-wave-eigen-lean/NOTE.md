# Notes on Eigenvalue Problems Associated with a Wave Equation on Open Domains: Constructive Lean 4 Universal Outgoing-Radiation No-Unstable-Real-Root Theorem & Damped Oscillatory Discriminant

- **Original Paper:** Jeffrey W. Banks, William D. Henshaw, Ngan Le, Donald W. Schwendeman, [arXiv:2612.01808](https://arxiv.org/abs/2612.01808)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e49270adbb5ed7a5`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_open_wave_eigen.py`](src/verify_open_wave_eigen.py), [`lean/OpenWaveEigen.lean`](lean/OpenWaveEigen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jeffrey W. Banks, William D. Henshaw, Ngan Le, Donald W. Schwendeman ([arXiv:2612.01808](https://arxiv.org/abs/2612.01808), *Notes on Eigenvalue Problems Associated with a Wave Equation on Open Domains*) analyze open-domain wave-equation eigenvalue problems governing stability of radiation boundary conditions in numerical wave solvers.

## Our Verified Contribution

1. **Universal Outgoing-Radiation No-Unstable-Real-Root Theorem & Damped Oscillatory Discriminant (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Routh-Hurwitz Radiation BC Stability Audit (Python `0/0/0`, `e49270adbb5ed7a5`):** exact-Q/integer verification.
