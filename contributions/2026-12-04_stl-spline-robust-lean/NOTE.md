# Robust Spline-based Planning for Signal Temporal Logic: Constructive Lean 4 Universal STL conjunction soundness proving a strictly positive lower bound `1 <= r` beneath two specification robustness margins (`r <= r1 ∧ r <= r2`) certifies strict satisfaction of both sub-specifications (`1 <= r1 ∧ 1 <= r2`) on `Int`

- **Original Paper:** Samuel Williams, Jyotirmoy Deshmukh, [arXiv:2612.00021](https://arxiv.org/abs/2612.00021)
- **Date (UTC):** 2026-12-04T07:17:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`192399e9914d1b4a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stl_spline_robust.py`](src/verify_stl_spline_robust.py), [`lean/StlSplineRobust.lean`](lean/StlSplineRobust.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samuel Williams, Jyotirmoy Deshmukh ([arXiv:2612.00021](https://arxiv.org/abs/2612.00021), *Robust Spline-based Planning for Signal Temporal Logic*) study Robust Spline-based Planning for Signal Temporal Logic.

## Our Verified Contribution

1. **Universal STL conjunction soundness proving a strictly positive lower bound `1 <= r` beneath two specification robustness margins (`r <= r1 ∧ r <= r2`) certifies strict satisfaction of both sub-specifications (`1 <= r1 ∧ 1 <= r2`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Robust Spline-Based STL Planning Conjunctive-Robustness Soundness) (Python `0/0/0`, `192399e9914d1b4a`):** exact-Q/integer verification.
