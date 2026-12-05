# Direct Numerical Simulations of Incompressible Homogeneous Turbulence under General Spatially Uniform Mean Velocity Gradients: Constructive Lean 4 Universal Velocity-Gradient Tensor Cardinality proving in spatial dimension `2 <= d`, the mean velocity-gradient matrix has `d * d` entries strictly exceeding `d < d * d` with `4 ≤ d * d`.

- **Original Paper:** Tamerlan Hajiyev, Emre Sefer, Ivan Otić et al., [arXiv:2611.39090](https://arxiv.org/abs/2611.39090)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5961a5e5c9ee4468`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_homog_turb_grad.py`](src/verify_homog_turb_grad.py), [`lean/HomogTurbGrad.lean`](lean/HomogTurbGrad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tamerlan Hajiyev, Emre Sefer, Ivan Otić et al. ([arXiv:2611.39090](https://arxiv.org/abs/2611.39090), *Direct Numerical Simulations of Incompressible Homogeneous Turbulence under General Spatially Uniform Mean Velocity Gradients*) study Direct Numerical Simulations of Incompressible Homogeneous Turbulence under General Spatially Uniform Mean Velocity Gradients.

## Our Verified Contribution

1. **Universal Velocity-Gradient Tensor Cardinality proving in spatial dimension `2 <= d`, the mean velocity-gradient matrix has `d * d` entries strictly exceeding `d < d * d` with `4 ≤ d * d`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Homogeneous-Turbulence Mean Velocity-Gradient Tensor Component Scaling) (Python `0/0/0`, `5961a5e5c9ee4468`):** exact-Q/integer verification.
