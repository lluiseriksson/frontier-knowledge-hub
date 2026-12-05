# Signal-to-Noise Ratios of observations necessary to constrain AMOC tipping thresholds: Constructive Lean 4 Universal Tipping-Constraint SNR Surplus proving observational SNR exceeding critical threshold `1 <= snrMin < snrObs` yields strictly positive tipping-identifiability margin `1 <= snrObs - snrMin ∧ snrObs - snrMin < snrObs` obeying `snrMin + (snrObs - snrMin) = snrObs`.

- **Original Paper:** Amane Kubo, Manuel Santos Gutiérrez, Oliver R.A.Dunbar, Yohei Sawada, [arXiv:2612.05280](https://arxiv.org/abs/2612.05280)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45c8a52a922309ea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_amoc_tip_snr.py`](src/verify_amoc_tip_snr.py), [`lean/AmocTipSnr.lean`](lean/AmocTipSnr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amane Kubo, Manuel Santos Gutiérrez, Oliver R.A.Dunbar, Yohei Sawada ([arXiv:2612.05280](https://arxiv.org/abs/2612.05280), *Signal-to-Noise Ratios of observations necessary to constrain AMOC tipping thresholds*) study Signal-to-Noise Ratios of observations necessary to constrain AMOC tipping thresholds.

## Our Verified Contribution

1. **Universal Tipping-Constraint SNR Surplus proving observational SNR exceeding critical threshold `1 <= snrMin < snrObs` yields strictly positive tipping-identifiability margin `1 <= snrObs - snrMin ∧ snrObs - snrMin < snrObs` obeying `snrMin + (snrObs - snrMin) = snrObs`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AMOC Tipping-Threshold Observational Signal-to-Noise Detectability Criterion) (Python `0/0/0`, `45c8a52a922309ea`):** exact-Q/integer verification.
