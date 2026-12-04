# Gaia DR4: Astrometric Binary Processing: Constructive Lean 4 Universal Binary-vs-Single Astrometric Parameter Bound proving nonzero orbital parameters `pOrb >= 1` added to 5-parameter astrometry `pSingle + pOrb = pBin` enforce `pSingle < pBin`

- **Original Paper:** F. Arenou, P. Panuzzo, N. Leclerc, J.-L. Halbwachs, S. Faes, W. Roux, U. Bastian, P. Gavras, H. Steidelmüller, S. Klioner, E. Gerlach, R. Geyer, J. Hernández, M. Ramos-Lerate, C. Babusiaux, J.-B. Delisle, B. Holl, J. Sahlmann, D. Ségransan, Y. Damerdji, N. Bauchet, G. Cassam-Chenaï, D. Teyssier, A. Barbier, D. Mohamed, A. Polidoro, D. Pourbaix, [arXiv:2612.04623](https://arxiv.org/abs/2612.04623)
- **Date (UTC):** 2026-12-04T12:06:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61d1a8c533f7e8b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_astbin.py`](src/verify_gaia_dr4_astbin.py), [`lean/GaiaDr4Astbin.lean`](lean/GaiaDr4Astbin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

F. Arenou, P. Panuzzo, N. Leclerc, J.-L. Halbwachs, S. Faes, W. Roux, U. Bastian, P. Gavras, H. Steidelmüller, S. Klioner, E. Gerlach, R. Geyer, J. Hernández, M. Ramos-Lerate, C. Babusiaux, J.-B. Delisle, B. Holl, J. Sahlmann, D. Ségransan, Y. Damerdji, N. Bauchet, G. Cassam-Chenaï, D. Teyssier, A. Barbier, D. Mohamed, A. Polidoro, D. Pourbaix ([arXiv:2612.04623](https://arxiv.org/abs/2612.04623), *Gaia DR4: Astrometric Binary Processing*) study Gaia DR4: Astrometric Binary Processing.

## Our Verified Contribution

1. **Universal Binary-vs-Single Astrometric Parameter Bound proving nonzero orbital parameters `pOrb >= 1` added to 5-parameter astrometry `pSingle + pOrb = pBin` enforce `pSingle < pBin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Astrometric Binary Orbital-Parameter Expansion Bound) (Python `0/0/0`, `61d1a8c533f7e8b8`):** exact-Q/integer verification.
