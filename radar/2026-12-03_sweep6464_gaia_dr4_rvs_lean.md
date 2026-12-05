# Sweep #6464 — Gaia Data Release 4. Derivation and publication of the RVS data products: Constructive Lean 4 Universal RVS Spectral-Window Bandwidth proving ordered spectrometer passband endpoints `1 <= lMin < lMax` define strictly positive Ca-II triplet bandwidth `1 <= lMax - lMin ∧ lMax - lMin < lMax` obeying `lMin + (lMax - lMin) = lMax` (`845 + 27 = 872 nm`). (`arXiv:2612.05093`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** P. Sartoretti, R. Blomme, A. Guerrier, D. Katz, P. Panuzzo, G. M. Seabroke, K. Benson, Y. Frémat, A. Lobel, R. Haigron, O. Marchal, M. Smith, S. Baker, A. Barbier, L. Casamiquela, D. Chosson, M. Cropper, Y. Damerdji, C. Dolding, E. Gosset, C. Hottier, T. Mazeh, F. Royer, O. Snaith, C. Soubiran, O. Vanel, K. Weingrill, C. Babusiaux, D. Bashi, N. Brouillet, E. Caffau, L. Chemin, M. David, S. Faigler, N. Leclerc, Sz. Mészáros, J. Portell, F. Thévenin, F. Crifo, L. Guy, G. Jasniewicz, M. Haywood, H. E. Huckle, G. Plum, N. Samaras, C. Turon, Y. Viala ([arXiv:2612.05093](https://arxiv.org/abs/2612.05093))
- **Contribution:** `contributions/2026-12-04_gaia-dr4-rvs-lean` (#6251)
- **Verification:** Python `0/0/0` (`54ad98fb0077054b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal RVS Spectral-Window Bandwidth proving ordered spectrometer passband endpoints `1 <= lMin < lMax` define strictly positive Ca-II triplet bandwidth `1 <= lMax - lMin ∧ lMax - lMin < lMax` obeying `lMin + (lMax - lMin) = lMax` (`845 + 27 = 872 nm`). (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gaia DR4 Radial Velocity Spectrometer Ca-II Triplet Passband Identity) (`0/0/0`):** exact arithmetic audit (`54ad98fb0077054b`).
