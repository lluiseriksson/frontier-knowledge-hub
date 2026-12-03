# Gaia Data Release 4: Spectroscopic characterisation of astrometric binaries via a line integral analysis of Gaia RVS spectra: Constructive Lean 4 Universal spectroscopic-binary semi-amplitude & systemic-velocity theorem (`2*vsys = vmax + vmin`, `2*K = vmax - vmin`)

- **Original Paper:** D. Bashi, T. Mazeh, S. Faigler, G. M. Seabroke, M. Cropper, C. Dolding, [arXiv:2612.02782](https://arxiv.org/abs/2612.02782)
- **Date (UTC):** 2026-12-03T22:41:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bbf13a2d52250778`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_rvs_semiamp.py`](src/verify_gaia_rvs_semiamp.py), [`lean/GaiaRvsSemiamp.lean`](lean/GaiaRvsSemiamp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

D. Bashi, T. Mazeh, S. Faigler, G. M. Seabroke, M. Cropper, C. Dolding ([arXiv:2612.02782](https://arxiv.org/abs/2612.02782), *Gaia Data Release 4: Spectroscopic characterisation of astrometric binaries via a line integral analysis of Gaia RVS spectra*) study Gaia Data Release 4: Spectroscopic characterisation of astrometric binaries via a line integral analysis of Gaia RVS spectra.

## Our Verified Contribution

1. **Universal spectroscopic-binary semi-amplitude & systemic-velocity theorem (`2*vsys = vmax + vmin`, `2*K = vmax - vmin`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Astrometric Binaries (`RVS`): Radial-Velocity Semi-Amplitude Identity) (Python `0/0/0`, `bbf13a2d52250778`):** exact-Q/integer verification.
