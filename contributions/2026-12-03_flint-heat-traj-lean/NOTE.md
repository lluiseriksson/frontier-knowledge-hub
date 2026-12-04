# FLINT: Finite-Time Heat-Flow Integration for Nonconvex Trajectory Optimization: Constructive Lean 4 Universal discrete heat-diffusion box-invariance bound proving any three-point stencil `(a, b, c)` bounded inside `[lo, hi]` preserves the interval bounds under uniform smoothing (`3 * lo <= a + b + c <= 3 * hi`) on `Int`

- **Original Paper:** Ram Vasudevan, Ryan Tsai, Seth Isaacson, Cesar E. Ramos Chuquiure, [arXiv:2612.00757](https://arxiv.org/abs/2612.00757)
- **Date (UTC):** 2026-12-04T07:17:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c0247e886ce3eddb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flint_heat_traj.py`](src/verify_flint_heat_traj.py), [`lean/FlintHeatTraj.lean`](lean/FlintHeatTraj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ram Vasudevan, Ryan Tsai, Seth Isaacson, Cesar E. Ramos Chuquiure ([arXiv:2612.00757](https://arxiv.org/abs/2612.00757), *FLINT: Finite-Time Heat-Flow Integration for Nonconvex Trajectory Optimization*) study FLINT: Finite-Time Heat-Flow Integration for Nonconvex Trajectory Optimization.

## Our Verified Contribution

1. **Universal discrete heat-diffusion box-invariance bound proving any three-point stencil `(a, b, c)` bounded inside `[lo, hi]` preserves the interval bounds under uniform smoothing (`3 * lo <= a + b + c <= 3 * hi`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FLINT Heat-Flow Three-Point Stencil Discrete Maximum Principle) (Python `0/0/0`, `c0247e886ce3eddb`):** exact-Q/integer verification.
