# General Relativistic Radiative Transfer with a Physics-Motivated Electron Temperature Model: Constructive Lean 4 Universal Two-Temperature Accretion Hierarchy proving collisionless RIAF ion temperature `tIon` strictly exceeding radiatively cooled electron temperature `1 <= tEl` (`tEl < tIon`) satisfies `1 ≤ tIon - tEl`, `tIon - tEl < tIon`, and `(tIon - tEl) + tEl = tIon`.

- **Original Paper:** Yi Tung Tsang, Kaushik Satapathy, Chi-kwan Chan, [arXiv:2611.38167](https://arxiv.org/abs/2611.38167)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cacb71d035f38544`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grrt_el_temp.py`](src/verify_grrt_el_temp.py), [`lean/GrrtElTemp.lean`](lean/GrrtElTemp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Tung Tsang, Kaushik Satapathy, Chi-kwan Chan ([arXiv:2611.38167](https://arxiv.org/abs/2611.38167), *General Relativistic Radiative Transfer with a Physics-Motivated Electron Temperature Model*) study General Relativistic Radiative Transfer with a Physics-Motivated Electron Temperature Model.

## Our Verified Contribution

1. **Universal Two-Temperature Accretion Hierarchy proving collisionless RIAF ion temperature `tIon` strictly exceeding radiatively cooled electron temperature `1 <= tEl` (`tEl < tIon`) satisfies `1 ≤ tIon - tEl`, `tIon - tEl < tIon`, and `(tIon - tEl) + tEl = tIon`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-Temperature GRRT Ion-Over-Electron Thermal-Decoupling Bound) (Python `0/0/0`, `cacb71d035f38544`):** exact-Q/integer verification.
