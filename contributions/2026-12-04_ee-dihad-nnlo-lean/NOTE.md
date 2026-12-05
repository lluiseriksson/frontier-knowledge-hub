# Dihadron Production in Electron-Positron Annihilation at Next-to-Next-to-Leading Order in QCD: Constructive Lean 4 Universal Dihadron Fragmentation Split proving NNLO `e+e- -> h1 h2 X` distribution `dTot` decomposed into one-loop NLO term `dNlo` and genuine two-loop NNLO correction `1 <= dNnlo` (`dNlo + dNnlo = dTot`) satisfies `dNlo < dTot` and `dTot - dNlo = dNnlo`.

- **Original Paper:** Long-Bin Chen, Wan-Li Ju, Hongxi Xing et al., [arXiv:2611.35668](https://arxiv.org/abs/2611.35668)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8eeb1f4c135ce3a6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ee_dihad_nnlo.py`](src/verify_ee_dihad_nnlo.py), [`lean/EeDihadNnlo.lean`](lean/EeDihadNnlo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Long-Bin Chen, Wan-Li Ju, Hongxi Xing et al. ([arXiv:2611.35668](https://arxiv.org/abs/2611.35668), *Dihadron Production in Electron-Positron Annihilation at Next-to-Next-to-Leading Order in QCD*) study Dihadron Production in Electron-Positron Annihilation at Next-to-Next-to-Leading Order in QCD.

## Our Verified Contribution

1. **Universal Dihadron Fragmentation Split proving NNLO `e+e- -> h1 h2 X` distribution `dTot` decomposed into one-loop NLO term `dNlo` and genuine two-loop NNLO correction `1 <= dNnlo` (`dNlo + dNnlo = dTot`) satisfies `dNlo < dTot` and `dTot - dNlo = dNnlo`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Electron-Positron Annihilation Dihadron NLO-Plus-NNLO QCD Cross-Section Split) (Python `0/0/0`, `8eeb1f4c135ce3a6`):** exact-Q/integer verification.
