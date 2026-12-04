# Homographic Navigation: Learning to Guide Planar Capture from a Single Reference Image: Constructive Lean 4 Universal Planar-Jacobian Scaling Multiplicativity proving scaling a 2x2 planar Jacobian `(a, b, c, d)` by integer factor `k` scales signed area determinant by `k * k`: `(k*a)*(k*d) - (k*b)*(k*c) = (k*k) * (a*d - b*c)`

- **Original Paper:** Dominik Kroupa, Marek Vaško, Adam Herout, [arXiv:2612.04993](https://arxiv.org/abs/2612.04993)
- **Date (UTC):** 2026-12-04T18:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9930c0fccee14ae0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_homog_nav_plan.py`](src/verify_homog_nav_plan.py), [`lean/HomogNavPlan.lean`](lean/HomogNavPlan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dominik Kroupa, Marek Vaško, Adam Herout ([arXiv:2612.04993](https://arxiv.org/abs/2612.04993), *Homographic Navigation: Learning to Guide Planar Capture from a Single Reference Image*) study Homographic Navigation: Learning to Guide Planar Capture from a Single Reference Image.

## Our Verified Contribution

1. **Universal Planar-Jacobian Scaling Multiplicativity proving scaling a 2x2 planar Jacobian `(a, b, c, d)` by integer factor `k` scales signed area determinant by `k * k`: `(k*a)*(k*d) - (k*b)*(k*c) = (k*k) * (a*d - b*c)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Homographic Planar Capture Navigation 2D-Affine Determinant Multiplicativity) (Python `0/0/0`, `9930c0fccee14ae0`):** exact-Q/integer verification.
