# Electrostatic correlations in electrolytes: Models and approximations: Constructive Lean 4 Universal Bulk Electroneutrality Identity proving balanced cation/anion charges `zP * nP = zM * nM` yield total unsigned ionic charge `zP * nP + zM * nM = 2 * (zP * nP)` and vanishing net imbalance `zP * nP - zM * nM = 0`.

- **Original Paper:** David Fertig, [arXiv:2612.05124](https://arxiv.org/abs/2612.05124)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d11144310fe72ba4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_elec_corr_mod.py`](src/verify_elec_corr_mod.py), [`lean/ElecCorrMod.lean`](lean/ElecCorrMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Fertig ([arXiv:2612.05124](https://arxiv.org/abs/2612.05124), *Electrostatic correlations in electrolytes: Models and approximations*) study Electrostatic correlations in electrolytes: Models and approximations.

## Our Verified Contribution

1. **Universal Bulk Electroneutrality Identity proving balanced cation/anion charges `zP * nP = zM * nM` yield total unsigned ionic charge `zP * nP + zM * nM = 2 * (zP * nP)` and vanishing net imbalance `zP * nP - zM * nM = 0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electrolyte Electroneutrality & Total Ionic Charge Identity) (Python `0/0/0`, `d11144310fe72ba4`):** exact-Q/integer verification.
