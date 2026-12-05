# Highly accurate first-principles models of molecular interactions: Constructive Lean 4 Universal Intermolecular-Energy Decomposition proving decomposing total binding magnitude `eTot = eDisp + eElec` with electrostatic/exchange part `1 <= eElec` strictly bounds dispersion share `eDisp < eTot` with `eTot - eDisp = eElec`.

- **Original Paper:** Alexander G. Donchev, Elizabeth Decolvenaere, Michael Bergdorf et al., [arXiv:2611.41399](https://arxiv.org/abs/2611.41399)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8bb72cf924058b9c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mol_int_firstp.py`](src/verify_mol_int_firstp.py), [`lean/MolIntFirstp.lean`](lean/MolIntFirstp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander G. Donchev, Elizabeth Decolvenaere, Michael Bergdorf et al. ([arXiv:2611.41399](https://arxiv.org/abs/2611.41399), *Highly accurate first-principles models of molecular interactions*) study Highly accurate first-principles models of molecular interactions.

## Our Verified Contribution

1. **Universal Intermolecular-Energy Decomposition proving decomposing total binding magnitude `eTot = eDisp + eElec` with electrostatic/exchange part `1 <= eElec` strictly bounds dispersion share `eDisp < eTot` with `eTot - eDisp = eElec`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (First-Principles Molecular-Interaction Energy-Decomposition Identity) (Python `0/0/0`, `8bb72cf924058b9c`):** exact-Q/integer verification.
