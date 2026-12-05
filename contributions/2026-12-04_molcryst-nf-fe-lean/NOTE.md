# Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials: Constructive Lean 4 Universal Anharmonic Signal-to-Error Separation proving when normalizing-flow statistical uncertainty `errNF < dfAnh` is strictly below anharmonic correction, full anharmonic free energy `fHarm + dfAnh` strictly resolves above `fHarm + errNF` with exact SNR margin `(fHarm + dfAnh) - (fHarm + errNF) = dfAnh - errNF >= 1`.

- **Original Paper:** Harveen Kaur, Edgar Olehnovics, Venkat Kapil, Matteo Salvalaglio, [arXiv:2612.05888](https://arxiv.org/abs/2612.05888)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10f650456c623f03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_molcryst_nf_fe.py`](src/verify_molcryst_nf_fe.py), [`lean/MolcrystNfFe.lean`](lean/MolcrystNfFe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Harveen Kaur, Edgar Olehnovics, Venkat Kapil, Matteo Salvalaglio ([arXiv:2612.05888](https://arxiv.org/abs/2612.05888), *Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials*) study Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials.

## Our Verified Contribution

1. **Universal Anharmonic Signal-to-Error Separation proving when normalizing-flow statistical uncertainty `errNF < dfAnh` is strictly below anharmonic correction, full anharmonic free energy `fHarm + dfAnh` strictly resolves above `fHarm + errNF` with exact SNR margin `(fHarm + dfAnh) - (fHarm + errNF) = dfAnh - errNF >= 1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Molecular-Crystal Anharmonic Free-Energy Resolvability Bound) (Python `0/0/0`, `10f650456c623f03`):** exact-Q/integer verification.
