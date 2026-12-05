# enCHASE: A pipeline for the calibration and analysis of CHASE/HIS observations: Constructive Lean 4 Universal Solar-Scan Yield Partition proving partitioning `tot` CHASE/HIS full-disc spectral scans into science-calibrated cubes `nCal` and flagged/rejected scans `1 <= nRej` (`nCal + nRej = tot`) satisfies `nCal < tot` and `tot - nCal = nRej`.

- **Original Paper:** Waleed Ajmal, Finlay J. Davis, Alexander G. M. Pietrow et al., [arXiv:2611.34364](https://arxiv.org/abs/2611.34364)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f1aab2fb47f8af2e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_enchase_his_cal.py`](src/verify_enchase_his_cal.py), [`lean/EnchaseHisCal.lean`](lean/EnchaseHisCal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Waleed Ajmal, Finlay J. Davis, Alexander G. M. Pietrow et al. ([arXiv:2611.34364](https://arxiv.org/abs/2611.34364), *enCHASE: A pipeline for the calibration and analysis of CHASE/HIS observations*) study enCHASE: A pipeline for the calibration and analysis of CHASE/HIS observations.

## Our Verified Contribution

1. **Universal Solar-Scan Yield Partition proving partitioning `tot` CHASE/HIS full-disc spectral scans into science-calibrated cubes `nCal` and flagged/rejected scans `1 <= nRej` (`nCal + nRej = tot`) satisfies `nCal < tot` and `tot - nCal = nRej`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (enCHASE CHASE/HIS H-Alpha Spectral-Scan Pipeline Calibration Yield Partition) (Python `0/0/0`, `f1aab2fb47f8af2e`):** exact-Q/integer verification.
