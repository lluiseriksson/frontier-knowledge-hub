# Sweep #6239 — Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials: Constructive Lean 4 Universal Anharmonic Signal-to-Error Separation proving when normalizing-flow statistical uncertainty `errNF < dfAnh` is strictly below anharmonic correction, full anharmonic free energy `fHarm + dfAnh` strictly resolves above `fHarm + errNF` with exact SNR margin `(fHarm + dfAnh) - (fHarm + errNF) = dfAnh - errNF >= 1`. (`arXiv:2612.05888`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Harveen Kaur, Edgar Olehnovics, Venkat Kapil, Matteo Salvalaglio ([arXiv:2612.05888](https://arxiv.org/abs/2612.05888))
- **Contribution:** `contributions/2026-12-04_molcryst-nf-fe-lean` (#6026)
- **Verification:** Python `0/0/0` (`10f650456c623f03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Anharmonic Signal-to-Error Separation proving when normalizing-flow statistical uncertainty `errNF < dfAnh` is strictly below anharmonic correction, full anharmonic free energy `fHarm + dfAnh` strictly resolves above `fHarm + errNF` with exact SNR margin `(fHarm + dfAnh) - (fHarm + errNF) = dfAnh - errNF >= 1`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Molecular-Crystal Anharmonic Free-Energy Resolvability Bound) (`0/0/0`):** exact arithmetic audit (`10f650456c623f03`).
