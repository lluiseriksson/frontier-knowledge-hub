# Sweep #6475 — Gaia Data Release 4: Processing and validation of Gaia photometry of Solar System Objects: Constructive Lean 4 Universal Transit-Validation Budget proving validated asteroid transits `nVal <= nObs` and flagged/rejected transits `nObs - nVal` conserve total observations `nVal + (nObs - nVal) = nObs`, with zero rejections iff `nVal = nObs`. (`arXiv:2612.05482`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** A. Cellino, L. Galluccio, K. Muinonen, P. Tanga, A. Dell'Oro, F. De Angeli, T. Pauwels, A. Penttila, W. Roux, A. Barbier, C. Fouron, A. Polidoro ([arXiv:2612.05482](https://arxiv.org/abs/2612.05482))
- **Contribution:** `contributions/2026-12-04_gaia-dr4-sso-lean` (#6262)
- **Verification:** Python `0/0/0` (`bf6ffb01c59475d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Transit-Validation Budget proving validated asteroid transits `nVal <= nObs` and flagged/rejected transits `nObs - nVal` conserve total observations `nVal + (nObs - nVal) = nObs`, with zero rejections iff `nVal = nObs`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gaia DR4 Solar-System Object Photometric Validation Conservation) (`0/0/0`):** exact arithmetic audit (`bf6ffb01c59475d7`).
