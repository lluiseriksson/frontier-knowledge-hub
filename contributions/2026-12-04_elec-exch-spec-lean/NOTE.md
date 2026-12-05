# Electron exchange matters in electron spectroscopy: Constructive Lean 4 Universal Exchange-Interference Reduction proving destructive fermion-exchange correction `1 <= sExc` reduces classical direct-scattering cross-section `sDir` to antisymmetrized net cross-section `sNet` (`sNet + sExc = sDir`), satisfying `sNet < sDir` and `sDir - sNet = sExc`.

- **Original Paper:** Michael J. Landry, Chuhang Liu, Ashley S. Dale et al., [arXiv:2611.33637](https://arxiv.org/abs/2611.33637)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`323e1f5347967fa5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_elec_exch_spec.py`](src/verify_elec_exch_spec.py), [`lean/ElecExchSpec.lean`](lean/ElecExchSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael J. Landry, Chuhang Liu, Ashley S. Dale et al. ([arXiv:2611.33637](https://arxiv.org/abs/2611.33637), *Electron exchange matters in electron spectroscopy*) study Electron exchange matters in electron spectroscopy.

## Our Verified Contribution

1. **Universal Exchange-Interference Reduction proving destructive fermion-exchange correction `1 <= sExc` reduces classical direct-scattering cross-section `sDir` to antisymmetrized net cross-section `sNet` (`sNet + sExc = sDir`), satisfying `sNet < sDir` and `sDir - sNet = sExc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electron-Spectroscopy Direct-vs-Exchange Differential Cross-Section Correction) (Python `0/0/0`, `323e1f5347967fa5`):** exact-Q/integer verification.
