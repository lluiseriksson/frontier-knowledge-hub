# The DECam MAGIC Survey: The Spatial Distribution of Low-metallicity Stars in Dwarf Spheroidal Galaxies: Constructive Lean 4 Universal Two-Population dSph Conservation proving metal-rich core stars `1 <= nMR` and extended metal-poor halo stars `1 <= nMP` strictly expand total catalog size `nMR < nMR + nMP ∧ nMP < nMR + nMP` with exact recovery `(nMR + nMP) - nMR = nMP`.

- **Original Paper:** F. O. Barbosa, A. Chiti, G. Limberg, A. B. Pace, K. Atzberger, W. Cerny, A. Chaturvedi, D. Crnojevic, A. P. Ji, N. Kallivayalil, C. E. Martínez-Vázquez, N. E. D. Noel, A. Pai, V. M. Placco, D. S. Prabhu, A. H. Riley, S. Rossi, D. J. Sand, C. R. Bom, J. L. Carlin, A. Drlica-Wagner, D. J. James, P. Massana, B. Mutlu-Pakdil, M. Navabi, G. S. Stringfellow, A. K. Vivas, [arXiv:2612.04899](https://arxiv.org/abs/2612.04899)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38d721d4286d44be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_decam_dsph_mp.py`](src/verify_decam_dsph_mp.py), [`lean/DecamDsphMp.lean`](lean/DecamDsphMp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

F. O. Barbosa, A. Chiti, G. Limberg, A. B. Pace, K. Atzberger, W. Cerny, A. Chaturvedi, D. Crnojevic, A. P. Ji, N. Kallivayalil, C. E. Martínez-Vázquez, N. E. D. Noel, A. Pai, V. M. Placco, D. S. Prabhu, A. H. Riley, S. Rossi, D. J. Sand, C. R. Bom, J. L. Carlin, A. Drlica-Wagner, D. J. James, P. Massana, B. Mutlu-Pakdil, M. Navabi, G. S. Stringfellow, A. K. Vivas ([arXiv:2612.04899](https://arxiv.org/abs/2612.04899), *The DECam MAGIC Survey: The Spatial Distribution of Low-metallicity Stars in Dwarf Spheroidal Galaxies*) study The DECam MAGIC Survey: The Spatial Distribution of Low-metallicity Stars in Dwarf Spheroidal Galaxies.

## Our Verified Contribution

1. **Universal Two-Population dSph Conservation proving metal-rich core stars `1 <= nMR` and extended metal-poor halo stars `1 <= nMP` strictly expand total catalog size `nMR < nMR + nMP ∧ nMP < nMR + nMP` with exact recovery `(nMR + nMP) - nMR = nMP`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DECam MAGIC Dwarf-Spheroidal Metal-Poor vs Metal-Rich Stellar Population Split) (Python `0/0/0`, `38d721d4286d44be`):** exact-Q/integer verification.
