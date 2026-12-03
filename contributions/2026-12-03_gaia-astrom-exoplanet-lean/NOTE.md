# Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery: Constructive Lean 4 Universal astrometric exoplanet-wobble scaling theorem (`α = Mp * a / (Ms * d)`)

- **Original Paper:** J. Sahlmann, J. -B. Delisle, B. Holl, D. Ségransan, A. Sozzetti, M. Pinamonti, [arXiv:2612.02820](https://arxiv.org/abs/2612.02820)
- **Date (UTC):** 2026-12-03T22:41:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cac248d3b13e06a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_astrom_exoplanet.py`](src/verify_gaia_astrom_exoplanet.py), [`lean/GaiaAstromExoplanet.lean`](lean/GaiaAstromExoplanet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. Sahlmann, J. -B. Delisle, B. Holl, D. Ségransan, A. Sozzetti, M. Pinamonti ([arXiv:2612.02820](https://arxiv.org/abs/2612.02820), *Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery*) study Gaia Data Release 4: Astrometric orbit determination for exoplanet discovery.

## Our Verified Contribution

1. **Universal astrometric exoplanet-wobble scaling theorem (`α = Mp * a / (Ms * d)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Astrometric Exoplanet Discovery: Wobble-Amplitude Mass–Orbit Scaling) (Python `0/0/0`, `cac248d3b13e06a3`):** exact-Q/integer verification.
