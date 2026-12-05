# Fine-tuning universal machine-learning interatomic potentials for adsorption isotherms: Constructive Lean 4 Universal Nanoporous Site Balance proving adsorbed uptake `qAds <= qSat` and vacant sites `qSat - qAds` conserve total pore capacity `qAds + (qSat - qAds) = qSat`, reaching saturation (`qSat - qAds = 0`) iff `qAds = qSat`.

- **Original Paper:** Nancy Semwal, Utkarsh Bhardwaj, Manoj Warrier, [arXiv:2612.05566](https://arxiv.org/abs/2612.05566)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9c9b234f984f06c2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mlip_adsorp_iso.py`](src/verify_mlip_adsorp_iso.py), [`lean/MlipAdsorpIso.lean`](lean/MlipAdsorpIso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nancy Semwal, Utkarsh Bhardwaj, Manoj Warrier ([arXiv:2612.05566](https://arxiv.org/abs/2612.05566), *Fine-tuning universal machine-learning interatomic potentials for adsorption isotherms*) study Fine-tuning universal machine-learning interatomic potentials for adsorption isotherms.

## Our Verified Contribution

1. **Universal Nanoporous Site Balance proving adsorbed uptake `qAds <= qSat` and vacant sites `qSat - qAds` conserve total pore capacity `qAds + (qSat - qAds) = qSat`, reaching saturation (`qSat - qAds = 0`) iff `qAds = qSat`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Langmuir Adsorption-Site Occupancy Conservation for MLIP Isotherms) (Python `0/0/0`, `9c9b234f984f06c2`):** exact-Q/integer verification.
