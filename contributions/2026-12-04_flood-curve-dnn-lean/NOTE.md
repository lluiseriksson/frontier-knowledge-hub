# Global Design Flood Curves with Uncertainty from a Density Neural Network Trained on Flood Records: Constructive Lean 4 Universal Return-Period Flood Quantile Ordering proving 10-, 50-, and 100-year flood quantiles `q10 < q50 < q100` satisfy `q10 < q100` and exact additive design margin `(q50 - q10) + (q100 - q50) = q100 - q10`.

- **Original Paper:** Chiranjib Chaudhuri, [arXiv:2612.04563](https://arxiv.org/abs/2612.04563)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c058532f07ffe837`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flood_curve_dnn.py`](src/verify_flood_curve_dnn.py), [`lean/FloodCurveDnn.lean`](lean/FloodCurveDnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chiranjib Chaudhuri ([arXiv:2612.04563](https://arxiv.org/abs/2612.04563), *Global Design Flood Curves with Uncertainty from a Density Neural Network Trained on Flood Records*) study Global Design Flood Curves with Uncertainty from a Density Neural Network Trained on Flood Records.

## Our Verified Contribution

1. **Universal Return-Period Flood Quantile Ordering proving 10-, 50-, and 100-year flood quantiles `q10 < q50 < q100` satisfy `q10 < q100` and exact additive design margin `(q50 - q10) + (q100 - q50) = q100 - q10`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Design Flood Return-Period Quantile Monotonicity Bracket) (Python `0/0/0`, `c058532f07ffe837`):** exact-Q/integer verification.
