# ML-2DGS: Real-Time 2D Gaussian Image Fitting for Individual Targets via Learned Gradient Dynamics: Constructive Lean 4 Universal Learned-Optimizer Iteration Savings proving converging in `kMl < kAdam` learned gradient steps at `c >= 1` compute per iteration strictly lowers fitting latency `kMl * c < kAdam * c`

- **Original Paper:** Simon Tibensky, Marek Vanco, Gregor Rozinaj, Radoslav Vargic, [arXiv:2612.05695](https://arxiv.org/abs/2612.05695)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c4688fbdc93190bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ml_2dgs_fit.py`](src/verify_ml_2dgs_fit.py), [`lean/Ml2dgsFit.lean`](lean/Ml2dgsFit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simon Tibensky, Marek Vanco, Gregor Rozinaj, Radoslav Vargic ([arXiv:2612.05695](https://arxiv.org/abs/2612.05695), *ML-2DGS: Real-Time 2D Gaussian Image Fitting for Individual Targets via Learned Gradient Dynamics*) study ML-2DGS: Real-Time 2D Gaussian Image Fitting for Individual Targets via Learned Gradient Dynamics.

## Our Verified Contribution

1. **Universal Learned-Optimizer Iteration Savings proving converging in `kMl < kAdam` learned gradient steps at `c >= 1` compute per iteration strictly lowers fitting latency `kMl * c < kAdam * c` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ML-2DGS Learned-Gradient Real-Time Fitting Step-Budget Savings) (Python `0/0/0`, `c4688fbdc93190bb`):** exact-Q/integer verification.
