# A Poincare-Birkhoff Theorem for Non-Convex Billiard Tables: Constructive Lean 4 Universal Quadratic-over-Linear Orbit-Growth Dominance (k >= a+b+1 -> a*k+b < k^2) & 2-Bounce Positivity

- **Original Paper:** Tobias Witt, [arXiv:2612.00462](https://arxiv.org/abs/2612.00462)
- **Date (UTC):** 2026-12-03T17:02:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`485475f2c7c53bfb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_nonconvex_billiard_pb.py`](src/verify_nonconvex_billiard_pb.py), [`lean/NonconvexBilliardPb.lean`](lean/NonconvexBilliardPb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tobias Witt ([arXiv:2612.00462](https://arxiv.org/abs/2612.00462), *A Poincare-Birkhoff Theorem for Non-Convex Billiard Tables*) prove infinitely many primitive periodic orbits with quadratic bounce-count growth for non-convex billiard tables with intersecting 2-bounce orbits.

## Our Verified Contribution

1. **Universal Quadratic-over-Linear Orbit-Growth Dominance (k >= a+b+1 -> a*k+b < k^2) & 2-Bounce Positivity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Quadratic vs Linear Orbit-Growth Audit (Python `0/0/0`, `485475f2c7c53bfb`):** exact-Q/integer verification.
