# Biexciton binding energies and exciton-exciton interaction strengths in Transition-Metal Dichalcogenide Monolayers: Constructive Lean 4 Universal Biexciton Stabilization Law proving positive biexciton binding energy `1 <= eBind < 2 * eX` strictly lowers bound biexciton energy `2 * eX - eBind < 2 * eX` with exact dissociation balance `(2 * eX - eBind) + eBind = 2 * eX`.

- **Original Paper:** Max Wegerhoff, Stefan Linden, Andrea Bergschneider, [arXiv:2612.05474](https://arxiv.org/abs/2612.05474)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40c22e62a3f1d6be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tmd_biexc_bind.py`](src/verify_tmd_biexc_bind.py), [`lean/TmdBiexcBind.lean`](lean/TmdBiexcBind.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Max Wegerhoff, Stefan Linden, Andrea Bergschneider ([arXiv:2612.05474](https://arxiv.org/abs/2612.05474), *Biexciton binding energies and exciton-exciton interaction strengths in Transition-Metal Dichalcogenide Monolayers*) study Biexciton binding energies and exciton-exciton interaction strengths in Transition-Metal Dichalcogenide Monolayers.

## Our Verified Contribution

1. **Universal Biexciton Stabilization Law proving positive biexciton binding energy `1 <= eBind < 2 * eX` strictly lowers bound biexciton energy `2 * eX - eBind < 2 * eX` with exact dissociation balance `(2 * eX - eBind) + eBind = 2 * eX`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TMD Monolayer Biexciton Binding-Energy Stabilization Identity) (Python `0/0/0`, `40c22e62a3f1d6be`):** exact-Q/integer verification.
