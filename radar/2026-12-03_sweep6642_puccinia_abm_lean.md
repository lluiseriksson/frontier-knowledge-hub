# Sweep #6642 — Climate-driven agent-based scenario modeling of Puccinia menthae epidemics in oregano-growing areas of northern Chile: Constructive Lean 4 Universal Botanical SIR Plant-Population Balance proving healthy oregano plants `sHlth`, rust-infected plants `1 <= iRust`, and defoliated/removed plants `rDef` satisfying `sHlth + iRust + rDef = nPl` obey `sHlth + rDef < nPl` with exact active-infection recovery `nPl - (sHlth + rDef) = iRust`. (`arXiv:2612.04700`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Nicolás Sáez ([arXiv:2612.04700](https://arxiv.org/abs/2612.04700))
- **Contribution:** `contributions/2026-12-04_puccinia-abm-lean` (#6381)
- **Verification:** Python `0/0/0` (`2a6bccd156ed7188`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Botanical SIR Plant-Population Balance proving healthy oregano plants `sHlth`, rust-infected plants `1 <= iRust`, and defoliated/removed plants `rDef` satisfying `sHlth + iRust + rDef = nPl` obey `sHlth + rDef < nPl` with exact active-infection recovery `nPl - (sHlth + rDef) = iRust`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Puccinia menthae Rust-Epidemic Crop-Canopy SIR Conservation Identity) (`0/0/0`):** exact arithmetic audit (`2a6bccd156ed7188`).
