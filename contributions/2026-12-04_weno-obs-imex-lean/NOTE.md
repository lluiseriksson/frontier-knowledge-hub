# High-Order and WENO Discretizations for Elliptic Obstacle and Free-Boundary Problems: Monotonicity Barriers, Filtered Schemes, and IMEX Acceleration: Constructive Lean 4 Universal Discrete Obstacle Projection Invariant proving the pointwise obstacle projection `max u phi` satisfies admissibility `phi <= max u phi`, monotonicity `u1 <= u2 -> max u1 phi <= max u2 phi`, and exact idempotence `max (max u phi) phi = max u phi`

- **Original Paper:** Peeyush Singh, [arXiv:2612.05605](https://arxiv.org/abs/2612.05605)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`70c5f96416f4763a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_weno_obs_imex.py`](src/verify_weno_obs_imex.py), [`lean/WenoObsImex.lean`](lean/WenoObsImex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peeyush Singh ([arXiv:2612.05605](https://arxiv.org/abs/2612.05605), *High-Order and WENO Discretizations for Elliptic Obstacle and Free-Boundary Problems: Monotonicity Barriers, Filtered Schemes, and IMEX Acceleration*) study High-Order and WENO Discretizations for Elliptic Obstacle and Free-Boundary Problems: Monotonicity Barriers, Filtered Schemes, and IMEX Acceleration.

## Our Verified Contribution

1. **Universal Discrete Obstacle Projection Invariant proving the pointwise obstacle projection `max u phi` satisfies admissibility `phi <= max u phi`, monotonicity `u1 <= u2 -> max u1 phi <= max u2 phi`, and exact idempotence `max (max u phi) phi = max u phi` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WENO Elliptic Obstacle Discrete Projection Admissibility & Idempotence) (Python `0/0/0`, `70c5f96416f4763a`):** exact-Q/integer verification.
