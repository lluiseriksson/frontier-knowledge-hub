# Sweep #7261 — enCHASE: A pipeline for the calibration and analysis of CHASE/HIS observations: Constructive Lean 4 Universal Solar-Scan Yield Partition proving partitioning `tot` CHASE/HIS full-disc spectral scans into science-calibrated cubes `nCal` and flagged/rejected scans `1 <= nRej` (`nCal + nRej = tot`) satisfies `nCal < tot` and `tot - nCal = nRej`. (`arXiv:2611.34364`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Waleed Ajmal, Finlay J. Davis, Alexander G. M. Pietrow et al. ([arXiv:2611.34364](https://arxiv.org/abs/2611.34364))
- **Contribution:** `contributions/2026-12-04_enchase-his-cal-lean` (#6999)
- **Verification:** Python `0/0/0` (`f1aab2fb47f8af2e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Solar-Scan Yield Partition proving partitioning `tot` CHASE/HIS full-disc spectral scans into science-calibrated cubes `nCal` and flagged/rejected scans `1 <= nRej` (`nCal + nRej = tot`) satisfies `nCal < tot` and `tot - nCal = nRej`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (enCHASE CHASE/HIS H-Alpha Spectral-Scan Pipeline Calibration Yield Partition) (`0/0/0`):** exact arithmetic audit (`f1aab2fb47f8af2e`).
