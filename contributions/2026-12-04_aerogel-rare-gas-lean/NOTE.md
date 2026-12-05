# Flow localization and rarefied gas flow in hierarchical porous aerogels: Constructive Lean 4 Universal Hierarchical-Pore Flux Partition proving total rarefied mass flux `tot = fMacro + meso` with mesoporous leakage `1 <= meso` satisfies `fMacro < tot` and exact mesoporous residual `tot - fMacro = meso`.

- **Original Paper:** Prakul Pandit, Rucha Kunte, Marina Schwan et al., [arXiv:2611.41385](https://arxiv.org/abs/2611.41385)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eeb49504fa6bde09`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aerogel_rare_gas.py`](src/verify_aerogel_rare_gas.py), [`lean/AerogelRareGas.lean`](lean/AerogelRareGas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Prakul Pandit, Rucha Kunte, Marina Schwan et al. ([arXiv:2611.41385](https://arxiv.org/abs/2611.41385), *Flow localization and rarefied gas flow in hierarchical porous aerogels*) study Flow localization and rarefied gas flow in hierarchical porous aerogels.

## Our Verified Contribution

1. **Universal Hierarchical-Pore Flux Partition proving total rarefied mass flux `tot = fMacro + meso` with mesoporous leakage `1 <= meso` satisfies `fMacro < tot` and exact mesoporous residual `tot - fMacro = meso`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hierarchical Porous-Aerogel Rarefied-Gas Flow-Localization Identity) (Python `0/0/0`, `eeb49504fa6bde09`):** exact-Q/integer verification.
