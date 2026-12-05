# Gaia Data Release 4: Deblending the RVS spectra: Constructive Lean 4 Universal Linear Spectral-Deblending Identity proving subtracting contaminant flux `1 <= fCont < fBlend` from a blended RVS window leaves strictly positive purified target flux `1 <= fBlend - fCont ∧ fBlend - fCont < fBlend` conserving `(fBlend - fCont) + fCont = fBlend`.

- **Original Paper:** G. M. Seabroke, P. Sartoretti, C. Allende Prieto, M. Cropper, K. Benson, H.E. Huckle, M. Smith, C. Dolding, S. Baker, Y. Fremat, E. Gosset, A. Guerrier, P. Panuzzo, D. Katz, F. Thevenin, R. Blomme, Y. Damerdji, R. Haigron, O. Marchal, L. Chemin, M. David, K. Weingrill, A. Lobel, G. Plum, N. Samaras, O. Snaith, C. Soubiran, O. Vanel, T. Zwitte, N. Brouillet, E. Caffau, F. Crifo, C. Fabre, F. Fragkoudi, A. Jean-Antoine Piccolo, C. Panem, Y. Lasne, N. Leclerc, A. Mastrobuono-Battisti, F. Royer, Y. Viala, J. Zorec, M. Taylor, [arXiv:2612.06128](https://arxiv.org/abs/2612.06128)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9eaa3790e271dec4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_debl.py`](src/verify_gaia_dr4_debl.py), [`lean/GaiaDr4Debl.lean`](lean/GaiaDr4Debl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

G. M. Seabroke, P. Sartoretti, C. Allende Prieto, M. Cropper, K. Benson, H.E. Huckle, M. Smith, C. Dolding, S. Baker, Y. Fremat, E. Gosset, A. Guerrier, P. Panuzzo, D. Katz, F. Thevenin, R. Blomme, Y. Damerdji, R. Haigron, O. Marchal, L. Chemin, M. David, K. Weingrill, A. Lobel, G. Plum, N. Samaras, O. Snaith, C. Soubiran, O. Vanel, T. Zwitte, N. Brouillet, E. Caffau, F. Crifo, C. Fabre, F. Fragkoudi, A. Jean-Antoine Piccolo, C. Panem, Y. Lasne, N. Leclerc, A. Mastrobuono-Battisti, F. Royer, Y. Viala, J. Zorec, M. Taylor ([arXiv:2612.06128](https://arxiv.org/abs/2612.06128), *Gaia Data Release 4: Deblending the RVS spectra*) study Gaia Data Release 4: Deblending the RVS spectra.

## Our Verified Contribution

1. **Universal Linear Spectral-Deblending Identity proving subtracting contaminant flux `1 <= fCont < fBlend` from a blended RVS window leaves strictly positive purified target flux `1 <= fBlend - fCont ∧ fBlend - fCont < fBlend` conserving `(fBlend - fCont) + fCont = fBlend`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 RVS Spectral Deblending Target-Contaminant Flux Conservation) (Python `0/0/0`, `9eaa3790e271dec4`):** exact-Q/integer verification.
