# Sweep #6225 — Fine-tuning universal machine-learning interatomic potentials for adsorption isotherms: Constructive Lean 4 Universal Nanoporous Site Balance proving adsorbed uptake `qAds <= qSat` and vacant sites `qSat - qAds` conserve total pore capacity `qAds + (qSat - qAds) = qSat`, reaching saturation (`qSat - qAds = 0`) iff `qAds = qSat`. (`arXiv:2612.05566`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Nancy Semwal, Utkarsh Bhardwaj, Manoj Warrier ([arXiv:2612.05566](https://arxiv.org/abs/2612.05566))
- **Contribution:** `contributions/2026-12-04_mlip-adsorp-iso-lean` (#6012)
- **Verification:** Python `0/0/0` (`9c9b234f984f06c2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Nanoporous Site Balance proving adsorbed uptake `qAds <= qSat` and vacant sites `qSat - qAds` conserve total pore capacity `qAds + (qSat - qAds) = qSat`, reaching saturation (`qSat - qAds = 0`) iff `qAds = qSat`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Langmuir Adsorption-Site Occupancy Conservation for MLIP Isotherms) (`0/0/0`):** exact arithmetic audit (`9c9b234f984f06c2`).
