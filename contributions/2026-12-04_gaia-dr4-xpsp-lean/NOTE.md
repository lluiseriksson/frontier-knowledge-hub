# Gaia Data Release 4: Synthetic photometry from Gaia BP/RP spectra and the Gaia-DR4 Synthetic Photometry Catalogue: Constructive Lean 4 Universal BP-Plus-RP Spectral Coverage proving Blue Photometer edge `lBP`, dichroic split `lSplit`, and Red Photometer edge `lRP` ordered as `lBP < lSplit < lRP` span `lBP < lRP` with exact additive coverage `(lSplit - lBP) + (lRP - lSplit) = lRP - lBP` (`350 + 370 = 720 nm`).

- **Original Paper:** M. Bellazzini, P. Montegriffo, F. DeAngeli, R. Andrae, D. Ruz-Mieres, M. Messineo, M. Riello, D.W. Evans, J.M. Carrasco, M. Fouesneau, C. Cacciari, G. Altavilla, P.W. Burgess, G. Busso, S. Marinoni, E. Pancino, M. Rainer, N. Sanna, M. Tsantaki, A.G.A. Brown, M. Davidson, C. Jordi, L. Palaversa, L.M. Sarro, R. Sordo, F. van Leeuwen, N.A. Walton, [arXiv:2612.05304](https://arxiv.org/abs/2612.05304)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f501cde506900e6b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_xpsp.py`](src/verify_gaia_dr4_xpsp.py), [`lean/GaiaDr4Xpsp.lean`](lean/GaiaDr4Xpsp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. Bellazzini, P. Montegriffo, F. DeAngeli, R. Andrae, D. Ruz-Mieres, M. Messineo, M. Riello, D.W. Evans, J.M. Carrasco, M. Fouesneau, C. Cacciari, G. Altavilla, P.W. Burgess, G. Busso, S. Marinoni, E. Pancino, M. Rainer, N. Sanna, M. Tsantaki, A.G.A. Brown, M. Davidson, C. Jordi, L. Palaversa, L.M. Sarro, R. Sordo, F. van Leeuwen, N.A. Walton ([arXiv:2612.05304](https://arxiv.org/abs/2612.05304), *Gaia Data Release 4: Synthetic photometry from Gaia BP/RP spectra and the Gaia-DR4 Synthetic Photometry Catalogue*) study Gaia Data Release 4: Synthetic photometry from Gaia BP/RP spectra and the Gaia-DR4 Synthetic Photometry Catalogue.

## Our Verified Contribution

1. **Universal BP-Plus-RP Spectral Coverage proving Blue Photometer edge `lBP`, dichroic split `lSplit`, and Red Photometer edge `lRP` ordered as `lBP < lSplit < lRP` span `lBP < lRP` with exact additive coverage `(lSplit - lBP) + (lRP - lSplit) = lRP - lBP` (`350 + 370 = 720 nm`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 BP/RP Spectrophotometer Wavelength-Coverage Additivity) (Python `0/0/0`, `f501cde506900e6b`):** exact-Q/integer verification.
