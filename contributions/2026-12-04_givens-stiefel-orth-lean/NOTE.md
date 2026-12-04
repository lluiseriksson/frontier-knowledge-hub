# Givens Rotations for Stiefel Manifold Optimization: Constructive Lean 4 Universal rational-Pythagorean Givens norm identity proving `(c * x - s * y)^2 + (s * x + c * y)^2 = (c^2 + s^2) * (x^2 + y^2)` holds identically for all integers `c, s, x, y` (confirming exact Stiefel isometry when `c^2 + s^2 = 1`)

- **Original Paper:** Xin Xu, [arXiv:2612.00854](https://arxiv.org/abs/2612.00854)
- **Date (UTC):** 2026-12-04T12:05:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`08a34d994b77dfea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_givens_stiefel_orth.py`](src/verify_givens_stiefel_orth.py), [`lean/GivensStiefelOrth.lean`](lean/GivensStiefelOrth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xin Xu ([arXiv:2612.00854](https://arxiv.org/abs/2612.00854), *Givens Rotations for Stiefel Manifold Optimization*) study Givens Rotations for Stiefel Manifold Optimization.

## Our Verified Contribution

1. **Universal rational-Pythagorean Givens norm identity proving `(c * x - s * y)^2 + (s * x + c * y)^2 = (c^2 + s^2) * (x^2 + y^2)` holds identically for all integers `c, s, x, y` (confirming exact Stiefel isometry when `c^2 + s^2 = 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Givens-Rotation Stiefel-Manifold Exact Norm-Preservation Identity) (Python `0/0/0`, `08a34d994b77dfea`):** exact-Q/integer verification.
