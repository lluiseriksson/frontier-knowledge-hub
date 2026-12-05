# Sweep #6594 — Signal-to-Noise Ratios of observations necessary to constrain AMOC tipping thresholds: Constructive Lean 4 Universal Tipping-Constraint SNR Surplus proving observational SNR exceeding critical threshold `1 <= snrMin < snrObs` yields strictly positive tipping-identifiability margin `1 <= snrObs - snrMin ∧ snrObs - snrMin < snrObs` obeying `snrMin + (snrObs - snrMin) = snrObs`. (`arXiv:2612.05280`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Amane Kubo, Manuel Santos Gutiérrez, Oliver R.A.Dunbar, Yohei Sawada ([arXiv:2612.05280](https://arxiv.org/abs/2612.05280))
- **Contribution:** `contributions/2026-12-04_amoc-tip-snr-lean` (#6333)
- **Verification:** Python `0/0/0` (`45c8a52a922309ea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Tipping-Constraint SNR Surplus proving observational SNR exceeding critical threshold `1 <= snrMin < snrObs` yields strictly positive tipping-identifiability margin `1 <= snrObs - snrMin ∧ snrObs - snrMin < snrObs` obeying `snrMin + (snrObs - snrMin) = snrObs`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AMOC Tipping-Threshold Observational Signal-to-Noise Detectability Criterion) (`0/0/0`):** exact arithmetic audit (`45c8a52a922309ea`).
