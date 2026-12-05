# JWST/MIRI analysis of star formation and supermassive black hole growth from cosmic dawn to cosmic noon: Constructive Lean 4 Universal Mid-IR Luminosity Decomposition proving total bolometric dust luminosity `lTot = lSf + lAgn` combining dust-obscured star formation `lSf` and hot AGN torus `1 <= lAgn` satisfies `lSf < lTot` and `lTot - lSf = lAgn`.

- **Original Paper:** Jordan C. J. D'Silva, Christopher J. Conselice, Duncan Austin et al., [arXiv:2611.37786](https://arxiv.org/abs/2611.37786)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`50d3bf5cafa8224b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_miri_sf_smbh.py`](src/verify_miri_sf_smbh.py), [`lean/MiriSfSmbh.lean`](lean/MiriSfSmbh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jordan C. J. D'Silva, Christopher J. Conselice, Duncan Austin et al. ([arXiv:2611.37786](https://arxiv.org/abs/2611.37786), *JWST/MIRI analysis of star formation and supermassive black hole growth from cosmic dawn to cosmic noon*) study JWST/MIRI analysis of star formation and supermassive black hole growth from cosmic dawn to cosmic noon.

## Our Verified Contribution

1. **Universal Mid-IR Luminosity Decomposition proving total bolometric dust luminosity `lTot = lSf + lAgn` combining dust-obscured star formation `lSf` and hot AGN torus `1 <= lAgn` satisfies `lSf < lTot` and `lTot - lSf = lAgn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (JWST/MIRI Cosmic-Dawn-to-Noon Star-Formation vs AGN Mid-IR Energy Conservation) (Python `0/0/0`, `50d3bf5cafa8224b`):** exact-Q/integer verification.
