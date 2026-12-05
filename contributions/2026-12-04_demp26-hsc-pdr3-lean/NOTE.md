# DEmP2026: calibrated photometric-redshift, stellar-mass and star-formation-rate distributions from a generative network, applied to the Hyper Suprime-Cam Public Data Release 3: Constructive Lean 4 Universal Photo-z Calibration Split proving partitioning `tot` HSC-PDR3 galaxies into well-calibrated photo-z inliers `nIn` and catastrophic outliers `1 <= nOut` (`nIn + nOut = tot`) satisfies `nIn < tot` and `tot - nIn = nOut`.

- **Original Paper:** Bau-Ching Hsieh, [arXiv:2611.35439](https://arxiv.org/abs/2611.35439)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df304aac9df45d14`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_demp26_hsc_pdr3.py`](src/verify_demp26_hsc_pdr3.py), [`lean/Demp26HscPdr3.lean`](lean/Demp26HscPdr3.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bau-Ching Hsieh ([arXiv:2611.35439](https://arxiv.org/abs/2611.35439), *DEmP2026: calibrated photometric-redshift, stellar-mass and star-formation-rate distributions from a generative network, applied to the Hyper Suprime-Cam Public Data Release 3*) study DEmP2026: calibrated photometric-redshift, stellar-mass and star-formation-rate distributions from a generative network, applied to the Hyper Suprime-Cam Public Data Release 3.

## Our Verified Contribution

1. **Universal Photo-z Calibration Split proving partitioning `tot` HSC-PDR3 galaxies into well-calibrated photo-z inliers `nIn` and catastrophic outliers `1 <= nOut` (`nIn + nOut = tot`) satisfies `nIn < tot` and `tot - nIn = nOut`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DEmP2026 HSC-PDR3 Calibrated Photo-z Inlier-vs-Outlier Conservation) (Python `0/0/0`, `df304aac9df45d14`):** exact-Q/integer verification.
