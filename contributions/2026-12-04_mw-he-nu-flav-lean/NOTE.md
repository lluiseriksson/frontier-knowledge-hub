# Measuring the flavor composition of high-energy neutrinos from the Milky Way: Constructive Lean 4 Universal Three-Flavor Normalization proving Earth-detected Galactic neutrino flux `fTot` partitioned across electron `fE`, muon `fMu`, and tau `1 <= fTau` flavors (`fE + fMu + fTau = fTot`) satisfies `fE + fMu < fTot` and `fTot - (fE + fMu) = fTau`.

- **Original Paper:** Mauricio Bustamante, [arXiv:2611.34797](https://arxiv.org/abs/2611.34797)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27c4744c8a076725`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mw_he_nu_flav.py`](src/verify_mw_he_nu_flav.py), [`lean/MwHeNuFlav.lean`](lean/MwHeNuFlav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mauricio Bustamante ([arXiv:2611.34797](https://arxiv.org/abs/2611.34797), *Measuring the flavor composition of high-energy neutrinos from the Milky Way*) study Measuring the flavor composition of high-energy neutrinos from the Milky Way.

## Our Verified Contribution

1. **Universal Three-Flavor Normalization proving Earth-detected Galactic neutrino flux `fTot` partitioned across electron `fE`, muon `fMu`, and tau `1 <= fTau` flavors (`fE + fMu + fTau = fTot`) satisfies `fE + fMu < fTot` and `fTot - (fE + fMu) = fTau`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Milky-Way High-Energy Neutrino Three-Flavor Simplex Unitarity Conservation) (Python `0/0/0`, `27c4744c8a076725`):** exact-Q/integer verification.
