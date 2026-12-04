# Sweep #5432 — High-Order and WENO Discretizations for Elliptic Obstacle and Free-Boundary Problems: Monotonicity Barriers, Filtered Schemes, and IMEX Acceleration: Constructive Lean 4 Universal Discrete Obstacle Projection Invariant proving the pointwise obstacle projection `max u phi` satisfies admissibility `phi <= max u phi`, monotonicity `u1 <= u2 -> max u1 phi <= max u2 phi`, and exact idempotence `max (max u phi) phi = max u phi` (`arXiv:2612.05605`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Peeyush Singh ([arXiv:2612.05605](https://arxiv.org/abs/2612.05605))
- **Contribution:** `contributions/2026-12-04_weno-obs-imex-lean` (#5268)
- **Verification:** Python `0/0/0` (`70c5f96416f4763a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Discrete Obstacle Projection Invariant proving the pointwise obstacle projection `max u phi` satisfies admissibility `phi <= max u phi`, monotonicity `u1 <= u2 -> max u1 phi <= max u2 phi`, and exact idempotence `max (max u phi) phi = max u phi` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (WENO Elliptic Obstacle Discrete Projection Admissibility & Idempotence) (`0/0/0`):** exact arithmetic audit (`70c5f96416f4763a`).
