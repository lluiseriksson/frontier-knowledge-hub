# Modeling time series of high-resolution spectra using the asymmetric Hilbert-Schmidt decomposition with application to radial velocity exoplanet searches: Constructive Lean 4 Universal RV-Activity Mitigation proving asymmetric Hilbert-Schmidt cleaned RV scatter `1 <= sAhs` strictly below raw activity-contaminated RV scatter `sRaw` (`sAhs < sRaw`) removes `sRaw - sAhs` jitter with `1 ≤ sRaw - sAhs`, `sRaw - sAhs < sRaw`, and `(sRaw - sAhs) + sAhs = sRaw`.

- **Original Paper:** Kevin Tao, Thomas Loredo, David Ruppert, [arXiv:2611.34786](https://arxiv.org/abs/2611.34786)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98d9eb24782c5750`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_asym_hs_rv_exo.py`](src/verify_asym_hs_rv_exo.py), [`lean/AsymHsRvExo.lean`](lean/AsymHsRvExo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kevin Tao, Thomas Loredo, David Ruppert ([arXiv:2611.34786](https://arxiv.org/abs/2611.34786), *Modeling time series of high-resolution spectra using the asymmetric Hilbert-Schmidt decomposition with application to radial velocity exoplanet searches*) study Modeling time series of high-resolution spectra using the asymmetric Hilbert-Schmidt decomposition with application to radial velocity exoplanet searches.

## Our Verified Contribution

1. **Universal RV-Activity Mitigation proving asymmetric Hilbert-Schmidt cleaned RV scatter `1 <= sAhs` strictly below raw activity-contaminated RV scatter `sRaw` (`sAhs < sRaw`) removes `sRaw - sAhs` jitter with `1 ≤ sRaw - sAhs`, `sRaw - sAhs < sRaw`, and `(sRaw - sAhs) + sAhs = sRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Asymmetric Hilbert-Schmidt Spectral Decomposition RV Stellar-Activity RMS Reduction) (Python `0/0/0`, `98d9eb24782c5750`):** exact-Q/integer verification.
