# Efficient Sample Size Determination with Net Benefit: Constructive Lean 4 Universal Clinical Net-Benefit Positivity proving true-positive clinical utility exceeding threshold-weighted false-positive harm `wFP < uTP` yields strictly positive net benefit `1 <= uTP - wFP` satisfying exact utility-harm conservation `wFP + (uTP - wFP) = uTP`.

- **Original Paper:** Luke Hagar, Mohsen Sadatsafavi, Trevor J. Thomson, Paul Gustafson, [arXiv:2612.06107](https://arxiv.org/abs/2612.06107)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1565c516c1c6cce6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ssd_net_benef.py`](src/verify_ssd_net_benef.py), [`lean/SsdNetBenef.lean`](lean/SsdNetBenef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luke Hagar, Mohsen Sadatsafavi, Trevor J. Thomson, Paul Gustafson ([arXiv:2612.06107](https://arxiv.org/abs/2612.06107), *Efficient Sample Size Determination with Net Benefit*) study Efficient Sample Size Determination with Net Benefit.

## Our Verified Contribution

1. **Universal Clinical Net-Benefit Positivity proving true-positive clinical utility exceeding threshold-weighted false-positive harm `wFP < uTP` yields strictly positive net benefit `1 <= uTP - wFP` satisfying exact utility-harm conservation `wFP + (uTP - wFP) = uTP`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Clinical Prediction-Model Decision-Curve Positive Net-Benefit Margin) (Python `0/0/0`, `1565c516c1c6cce6`):** exact-Q/integer verification.
