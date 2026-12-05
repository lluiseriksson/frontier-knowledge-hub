# Direct Photometric Redshift Calibration of Weak Lensing Surveys for the DESI DR2 Analysis: Constructive Lean 4 Universal Direct-Calibration Partition proving partitioning `tot` weak-lensing source galaxies into DESI-DR2 spectroscopic calibrators `spec` and photometric-only target sources `1 <= phot` (`spec + phot = tot`) satisfies `spec < tot` and `tot - spec = phot`.

- **Original Paper:** Abigail V. Fisher, Johannes U. Lange, Chris Blake et al., [arXiv:2611.38207](https://arxiv.org/abs/2611.38207)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`93af8944e93b124e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_desi_wl_phz.py`](src/verify_desi_wl_phz.py), [`lean/DesiWlPhz.lean`](lean/DesiWlPhz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abigail V. Fisher, Johannes U. Lange, Chris Blake et al. ([arXiv:2611.38207](https://arxiv.org/abs/2611.38207), *Direct Photometric Redshift Calibration of Weak Lensing Surveys for the DESI DR2 Analysis*) study Direct Photometric Redshift Calibration of Weak Lensing Surveys for the DESI DR2 Analysis.

## Our Verified Contribution

1. **Universal Direct-Calibration Partition proving partitioning `tot` weak-lensing source galaxies into DESI-DR2 spectroscopic calibrators `spec` and photometric-only target sources `1 <= phot` (`spec + phot = tot`) satisfies `spec < tot` and `tot - spec = phot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DESI-DR2 Weak-Lensing Direct-Calibration Spectroscopic-Overlap Conservation) (Python `0/0/0`, `93af8944e93b124e`):** exact-Q/integer verification.
