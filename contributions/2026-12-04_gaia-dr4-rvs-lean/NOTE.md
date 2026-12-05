# Gaia Data Release 4. Derivation and publication of the RVS data products: Constructive Lean 4 Universal RVS Spectral-Window Bandwidth proving ordered spectrometer passband endpoints `1 <= lMin < lMax` define strictly positive Ca-II triplet bandwidth `1 <= lMax - lMin ∧ lMax - lMin < lMax` obeying `lMin + (lMax - lMin) = lMax` (`845 + 27 = 872 nm`).

- **Original Paper:** P. Sartoretti, R. Blomme, A. Guerrier, D. Katz, P. Panuzzo, G. M. Seabroke, K. Benson, Y. Frémat, A. Lobel, R. Haigron, O. Marchal, M. Smith, S. Baker, A. Barbier, L. Casamiquela, D. Chosson, M. Cropper, Y. Damerdji, C. Dolding, E. Gosset, C. Hottier, T. Mazeh, F. Royer, O. Snaith, C. Soubiran, O. Vanel, K. Weingrill, C. Babusiaux, D. Bashi, N. Brouillet, E. Caffau, L. Chemin, M. David, S. Faigler, N. Leclerc, Sz. Mészáros, J. Portell, F. Thévenin, F. Crifo, L. Guy, G. Jasniewicz, M. Haywood, H. E. Huckle, G. Plum, N. Samaras, C. Turon, Y. Viala, [arXiv:2612.05093](https://arxiv.org/abs/2612.05093)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`54ad98fb0077054b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_rvs.py`](src/verify_gaia_dr4_rvs.py), [`lean/GaiaDr4Rvs.lean`](lean/GaiaDr4Rvs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

P. Sartoretti, R. Blomme, A. Guerrier, D. Katz, P. Panuzzo, G. M. Seabroke, K. Benson, Y. Frémat, A. Lobel, R. Haigron, O. Marchal, M. Smith, S. Baker, A. Barbier, L. Casamiquela, D. Chosson, M. Cropper, Y. Damerdji, C. Dolding, E. Gosset, C. Hottier, T. Mazeh, F. Royer, O. Snaith, C. Soubiran, O. Vanel, K. Weingrill, C. Babusiaux, D. Bashi, N. Brouillet, E. Caffau, L. Chemin, M. David, S. Faigler, N. Leclerc, Sz. Mészáros, J. Portell, F. Thévenin, F. Crifo, L. Guy, G. Jasniewicz, M. Haywood, H. E. Huckle, G. Plum, N. Samaras, C. Turon, Y. Viala ([arXiv:2612.05093](https://arxiv.org/abs/2612.05093), *Gaia Data Release 4. Derivation and publication of the RVS data products*) study Gaia Data Release 4. Derivation and publication of the RVS data products.

## Our Verified Contribution

1. **Universal RVS Spectral-Window Bandwidth proving ordered spectrometer passband endpoints `1 <= lMin < lMax` define strictly positive Ca-II triplet bandwidth `1 <= lMax - lMin ∧ lMax - lMin < lMax` obeying `lMin + (lMax - lMin) = lMax` (`845 + 27 = 872 nm`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Radial Velocity Spectrometer Ca-II Triplet Passband Identity) (Python `0/0/0`, `54ad98fb0077054b`):** exact-Q/integer verification.
