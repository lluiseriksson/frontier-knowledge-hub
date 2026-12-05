# Gaia Data Release 4: Processing and validation of Gaia photometry of Solar System Objects: Constructive Lean 4 Universal Transit-Validation Budget proving validated asteroid transits `nVal <= nObs` and flagged/rejected transits `nObs - nVal` conserve total observations `nVal + (nObs - nVal) = nObs`, with zero rejections iff `nVal = nObs`.

- **Original Paper:** A. Cellino, L. Galluccio, K. Muinonen, P. Tanga, A. Dell'Oro, F. De Angeli, T. Pauwels, A. Penttila, W. Roux, A. Barbier, C. Fouron, A. Polidoro, [arXiv:2612.05482](https://arxiv.org/abs/2612.05482)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf6ffb01c59475d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_dr4_sso.py`](src/verify_gaia_dr4_sso.py), [`lean/GaiaDr4Sso.lean`](lean/GaiaDr4Sso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Cellino, L. Galluccio, K. Muinonen, P. Tanga, A. Dell'Oro, F. De Angeli, T. Pauwels, A. Penttila, W. Roux, A. Barbier, C. Fouron, A. Polidoro ([arXiv:2612.05482](https://arxiv.org/abs/2612.05482), *Gaia Data Release 4: Processing and validation of Gaia photometry of Solar System Objects*) study Gaia Data Release 4: Processing and validation of Gaia photometry of Solar System Objects.

## Our Verified Contribution

1. **Universal Transit-Validation Budget proving validated asteroid transits `nVal <= nObs` and flagged/rejected transits `nObs - nVal` conserve total observations `nVal + (nObs - nVal) = nObs`, with zero rejections iff `nVal = nObs`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 Solar-System Object Photometric Validation Conservation) (Python `0/0/0`, `bf6ffb01c59475d7`):** exact-Q/integer verification.
