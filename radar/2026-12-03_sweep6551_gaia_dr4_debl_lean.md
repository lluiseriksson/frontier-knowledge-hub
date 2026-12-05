# Sweep #6551 — Gaia Data Release 4: Deblending the RVS spectra: Constructive Lean 4 Universal Linear Spectral-Deblending Identity proving subtracting contaminant flux `1 <= fCont < fBlend` from a blended RVS window leaves strictly positive purified target flux `1 <= fBlend - fCont ∧ fBlend - fCont < fBlend` conserving `(fBlend - fCont) + fCont = fBlend`. (`arXiv:2612.06128`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** G. M. Seabroke, P. Sartoretti, C. Allende Prieto, M. Cropper, K. Benson, H.E. Huckle, M. Smith, C. Dolding, S. Baker, Y. Fremat, E. Gosset, A. Guerrier, P. Panuzzo, D. Katz, F. Thevenin, R. Blomme, Y. Damerdji, R. Haigron, O. Marchal, L. Chemin, M. David, K. Weingrill, A. Lobel, G. Plum, N. Samaras, O. Snaith, C. Soubiran, O. Vanel, T. Zwitte, N. Brouillet, E. Caffau, F. Crifo, C. Fabre, F. Fragkoudi, A. Jean-Antoine Piccolo, C. Panem, Y. Lasne, N. Leclerc, A. Mastrobuono-Battisti, F. Royer, Y. Viala, J. Zorec, M. Taylor ([arXiv:2612.06128](https://arxiv.org/abs/2612.06128))
- **Contribution:** `contributions/2026-12-04_gaia-dr4-debl-lean` (#6290)
- **Verification:** Python `0/0/0` (`9eaa3790e271dec4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Linear Spectral-Deblending Identity proving subtracting contaminant flux `1 <= fCont < fBlend` from a blended RVS window leaves strictly positive purified target flux `1 <= fBlend - fCont ∧ fBlend - fCont < fBlend` conserving `(fBlend - fCont) + fCont = fBlend`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gaia DR4 RVS Spectral Deblending Target-Contaminant Flux Conservation) (`0/0/0`):** exact arithmetic audit (`9eaa3790e271dec4`).
