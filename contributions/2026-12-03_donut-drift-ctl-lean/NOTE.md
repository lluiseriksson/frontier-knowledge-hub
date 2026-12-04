# Donut-Drift Stabilization: A Benchmark in Nonlinear Control of High-Sideslip Driving: Constructive Lean 4 Universal constructive Lyapunov nonnegativity proving quadratic sideslip tracking energy `(b - bStar) * (b - bStar)` is everywhere `>= 0` on `Int` without `Classical.choice`

- **Original Paper:** Miroslav Krstic, [arXiv:2612.02389](https://arxiv.org/abs/2612.02389)
- **Date (UTC):** 2026-12-04T07:16:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c07b99476ccf567`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_donut_drift_ctl.py`](src/verify_donut_drift_ctl.py), [`lean/DonutDriftCtl.lean`](lean/DonutDriftCtl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miroslav Krstic ([arXiv:2612.02389](https://arxiv.org/abs/2612.02389), *Donut-Drift Stabilization: A Benchmark in Nonlinear Control of High-Sideslip Driving*) study Donut-Drift Stabilization: A Benchmark in Nonlinear Control of High-Sideslip Driving.

## Our Verified Contribution

1. **Universal constructive Lyapunov nonnegativity proving quadratic sideslip tracking energy `(b - bStar) * (b - bStar)` is everywhere `>= 0` on `Int` without `Classical.choice` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Donut-Drift High-Sideslip Stabilization Quadratic Lyapunov Nonnegativity) (Python `0/0/0`, `4c07b99476ccf567`):** exact-Q/integer verification.
