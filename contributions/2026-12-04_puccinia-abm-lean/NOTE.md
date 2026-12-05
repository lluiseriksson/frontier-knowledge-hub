# Climate-driven agent-based scenario modeling of Puccinia menthae epidemics in oregano-growing areas of northern Chile: Constructive Lean 4 Universal Botanical SIR Plant-Population Balance proving healthy oregano plants `sHlth`, rust-infected plants `1 <= iRust`, and defoliated/removed plants `rDef` satisfying `sHlth + iRust + rDef = nPl` obey `sHlth + rDef < nPl` with exact active-infection recovery `nPl - (sHlth + rDef) = iRust`.

- **Original Paper:** Nicolás Sáez, [arXiv:2612.04700](https://arxiv.org/abs/2612.04700)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a6bccd156ed7188`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_puccinia_abm.py`](src/verify_puccinia_abm.py), [`lean/PucciniaAbm.lean`](lean/PucciniaAbm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolás Sáez ([arXiv:2612.04700](https://arxiv.org/abs/2612.04700), *Climate-driven agent-based scenario modeling of Puccinia menthae epidemics in oregano-growing areas of northern Chile*) study Climate-driven agent-based scenario modeling of Puccinia menthae epidemics in oregano-growing areas of northern Chile.

## Our Verified Contribution

1. **Universal Botanical SIR Plant-Population Balance proving healthy oregano plants `sHlth`, rust-infected plants `1 <= iRust`, and defoliated/removed plants `rDef` satisfying `sHlth + iRust + rDef = nPl` obey `sHlth + rDef < nPl` with exact active-infection recovery `nPl - (sHlth + rDef) = iRust`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Puccinia menthae Rust-Epidemic Crop-Canopy SIR Conservation Identity) (Python `0/0/0`, `2a6bccd156ed7188`):** exact-Q/integer verification.
