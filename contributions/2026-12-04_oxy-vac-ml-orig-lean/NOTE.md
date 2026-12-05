# Uncovering the Electronic and Structural Origins of Oxygen-Vacancy Formation Energies through Data-Driven Learning: Constructive Lean 4 Universal Vacancy-Energy Decomposition proving oxygen-vacancy formation energy `eTot` split into electronic bond-breaking contribution `eEl` and lattice-structural relaxation contribution `1 <= eStr` (`eEl + eStr = eTot`) satisfies `eEl < eTot` and `eTot - eEl = eStr`.

- **Original Paper:** Zhenhao Zhou, Yi Li, Yang Cao et al., [arXiv:2611.37684](https://arxiv.org/abs/2611.37684)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c6244c34b221a4bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_oxy_vac_ml_orig.py`](src/verify_oxy_vac_ml_orig.py), [`lean/OxyVacMlOrig.lean`](lean/OxyVacMlOrig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenhao Zhou, Yi Li, Yang Cao et al. ([arXiv:2611.37684](https://arxiv.org/abs/2611.37684), *Uncovering the Electronic and Structural Origins of Oxygen-Vacancy Formation Energies through Data-Driven Learning*) study Uncovering the Electronic and Structural Origins of Oxygen-Vacancy Formation Energies through Data-Driven Learning.

## Our Verified Contribution

1. **Universal Vacancy-Energy Decomposition proving oxygen-vacancy formation energy `eTot` split into electronic bond-breaking contribution `eEl` and lattice-structural relaxation contribution `1 <= eStr` (`eEl + eStr = eTot`) satisfies `eEl < eTot` and `eTot - eEl = eStr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Oxide Oxygen-Vacancy Formation-Energy Electronic-vs-Structural Decomposition) (Python `0/0/0`, `c6244c34b221a4bb`):** exact-Q/integer verification.
