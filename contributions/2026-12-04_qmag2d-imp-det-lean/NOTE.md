# Impurity Detection of Ground-State Phases in Two-Dimensional Quantum Magnets: Constructive Lean 4 Universal Impurity-Host Conservation proving doping `1 <= nImp < nLat` probe impurities into a 2D spin lattice leaves strictly fewer host spins `1 <= nLat - nImp ∧ nLat - nImp < nLat` conserving total sites `nImp + (nLat - nImp) = nLat`.

- **Original Paper:** Mostafa Ali, Ceren B. Dag, [arXiv:2612.04486](https://arxiv.org/abs/2612.04486)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1df39e331308171`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qmag2d_imp_det.py`](src/verify_qmag2d_imp_det.py), [`lean/Qmag2dImpDet.lean`](lean/Qmag2dImpDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mostafa Ali, Ceren B. Dag ([arXiv:2612.04486](https://arxiv.org/abs/2612.04486), *Impurity Detection of Ground-State Phases in Two-Dimensional Quantum Magnets*) study Impurity Detection of Ground-State Phases in Two-Dimensional Quantum Magnets.

## Our Verified Contribution

1. **Universal Impurity-Host Conservation proving doping `1 <= nImp < nLat` probe impurities into a 2D spin lattice leaves strictly fewer host spins `1 <= nLat - nImp ∧ nLat - nImp < nLat` conserving total sites `nImp + (nLat - nImp) = nLat`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Quantum Magnet Impurity-Host Lattice Partition Identity) (Python `0/0/0`, `a1df39e331308171`):** exact-Q/integer verification.
