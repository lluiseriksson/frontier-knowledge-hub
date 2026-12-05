# Sweep #7228 — Modeling time series of high-resolution spectra using the asymmetric Hilbert-Schmidt decomposition with application to radial velocity exoplanet searches: Constructive Lean 4 Universal RV-Activity Mitigation proving asymmetric Hilbert-Schmidt cleaned RV scatter `1 <= sAhs` strictly below raw activity-contaminated RV scatter `sRaw` (`sAhs < sRaw`) removes `sRaw - sAhs` jitter with `1 ≤ sRaw - sAhs`, `sRaw - sAhs < sRaw`, and `(sRaw - sAhs) + sAhs = sRaw`. (`arXiv:2611.34786`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Kevin Tao, Thomas Loredo, David Ruppert ([arXiv:2611.34786](https://arxiv.org/abs/2611.34786))
- **Contribution:** `contributions/2026-12-04_asym-hs-rv-exo-lean` (#6966)
- **Verification:** Python `0/0/0` (`98d9eb24782c5750`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal RV-Activity Mitigation proving asymmetric Hilbert-Schmidt cleaned RV scatter `1 <= sAhs` strictly below raw activity-contaminated RV scatter `sRaw` (`sAhs < sRaw`) removes `sRaw - sAhs` jitter with `1 ≤ sRaw - sAhs`, `sRaw - sAhs < sRaw`, and `(sRaw - sAhs) + sAhs = sRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Asymmetric Hilbert-Schmidt Spectral Decomposition RV Stellar-Activity RMS Reduction) (`0/0/0`):** exact arithmetic audit (`98d9eb24782c5750`).
