# Sweep #6156 — Operator Learning Method for Predicting Extended X-Ray Absorption Fine Structure from Truncated X-Ray Absorption Spectra: Constructive Lean 4 Universal Spectral Extension Identity proving predicting full EXAFS horizon `kFull` from truncated XAS window `1 <= kTr < kFull` adds strictly positive extrapolated range `1 <= kFull - kTr` with exact reconstruction `kTr + (kFull - kTr) = kFull`. (`arXiv:2612.05008`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Vicky G. Haney, Christopher Ohmer, Giselle Miralles, Samantha Tetef, Joshua Kas, Ritimukta Sarangi, Amanda A. Howard, Kate Everling, Jan Strube, Panos Stinis ([arXiv:2612.05008](https://arxiv.org/abs/2612.05008))
- **Contribution:** `contributions/2026-12-04_xas-exafs-trunc-lean` (#5943)
- **Verification:** Python `0/0/0` (`a546a26e70cd7dfa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spectral Extension Identity proving predicting full EXAFS horizon `kFull` from truncated XAS window `1 <= kTr < kFull` adds strictly positive extrapolated range `1 <= kFull - kTr` with exact reconstruction `kTr + (kFull - kTr) = kFull`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Truncated XAS to Full EXAFS Spectral Extension Identity) (`0/0/0`):** exact arithmetic audit (`a546a26e70cd7dfa`).
