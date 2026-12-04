# Reconstruction-Based Sobolev Supervision for Time Series Forecasting: Constructive Lean 4 Universal Discrete Sobolev H1 Dominance proving for any signed value residual `eVal : Int` and first-difference slope residual `eSlope : Int`, the discrete Sobolev squared loss `eVal*eVal + eSlope*eSlope` dominates both `L2` error `eVal*eVal` and derivative error `eSlope*eSlope`

- **Original Paper:** Haochen Xu, Linduo Huang, Songqiao Han, Minqi Jiang, [arXiv:2612.05039](https://arxiv.org/abs/2612.05039)
- **Date (UTC):** 2026-12-04T19:00:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9c6818d1bbfcb769`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sobolev_ts_sup.py`](src/verify_sobolev_ts_sup.py), [`lean/SobolevTsSup.lean`](lean/SobolevTsSup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haochen Xu, Linduo Huang, Songqiao Han, Minqi Jiang ([arXiv:2612.05039](https://arxiv.org/abs/2612.05039), *Reconstruction-Based Sobolev Supervision for Time Series Forecasting*) study Reconstruction-Based Sobolev Supervision for Time Series Forecasting.

## Our Verified Contribution

1. **Universal Discrete Sobolev H1 Dominance proving for any signed value residual `eVal : Int` and first-difference slope residual `eSlope : Int`, the discrete Sobolev squared loss `eVal*eVal + eSlope*eSlope` dominates both `L2` error `eVal*eVal` and derivative error `eSlope*eSlope` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Reconstruction-Based Sobolev H1-Norm Domination Over L2-Norm) (Python `0/0/0`, `9c6818d1bbfcb769`):** exact-Q/integer verification.
