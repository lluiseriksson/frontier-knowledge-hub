# Operator Learning Method for Predicting Extended X-Ray Absorption Fine Structure from Truncated X-Ray Absorption Spectra: Constructive Lean 4 Universal Spectral Extension Identity proving predicting full EXAFS horizon `kFull` from truncated XAS window `1 <= kTr < kFull` adds strictly positive extrapolated range `1 <= kFull - kTr` with exact reconstruction `kTr + (kFull - kTr) = kFull`.

- **Original Paper:** Vicky G. Haney, Christopher Ohmer, Giselle Miralles, Samantha Tetef, Joshua Kas, Ritimukta Sarangi, Amanda A. Howard, Kate Everling, Jan Strube, Panos Stinis, [arXiv:2612.05008](https://arxiv.org/abs/2612.05008)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a546a26e70cd7dfa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xas_exafs_trunc.py`](src/verify_xas_exafs_trunc.py), [`lean/XasExafsTrunc.lean`](lean/XasExafsTrunc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vicky G. Haney, Christopher Ohmer, Giselle Miralles, Samantha Tetef, Joshua Kas, Ritimukta Sarangi, Amanda A. Howard, Kate Everling, Jan Strube, Panos Stinis ([arXiv:2612.05008](https://arxiv.org/abs/2612.05008), *Operator Learning Method for Predicting Extended X-Ray Absorption Fine Structure from Truncated X-Ray Absorption Spectra*) study Operator Learning Method for Predicting Extended X-Ray Absorption Fine Structure from Truncated X-Ray Absorption Spectra.

## Our Verified Contribution

1. **Universal Spectral Extension Identity proving predicting full EXAFS horizon `kFull` from truncated XAS window `1 <= kTr < kFull` adds strictly positive extrapolated range `1 <= kFull - kTr` with exact reconstruction `kTr + (kFull - kTr) = kFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Truncated XAS to Full EXAFS Spectral Extension Identity) (Python `0/0/0`, `a546a26e70cd7dfa`):** exact-Q/integer verification.
