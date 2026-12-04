# PEACH: Grasping Fast, Accelerating Objects with a VLA and High-Speed Vision: Constructive Lean 4 Universal Constant-Acceleration Intercept Bound proving that for non-negative initial position `x0`, velocity `v0`, acceleration `a`, and horizon `t1 <= t2`, exact twice-displacement `2*x0 + 2*v0*t + a*(t*t)` is monotone non-decreasing in horizon `t`

- **Original Paper:** Taiga Ohbe, Taku Senoo, Atsushi Konno, [arXiv:2612.05027](https://arxiv.org/abs/2612.05027)
- **Date (UTC):** 2026-12-04T19:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a74205913724e950`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_peach_fast_grasp.py`](src/verify_peach_fast_grasp.py), [`lean/PeachFastGrasp.lean`](lean/PeachFastGrasp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Taiga Ohbe, Taku Senoo, Atsushi Konno ([arXiv:2612.05027](https://arxiv.org/abs/2612.05027), *PEACH: Grasping Fast, Accelerating Objects with a VLA and High-Speed Vision*) study PEACH: Grasping Fast, Accelerating Objects with a VLA and High-Speed Vision.

## Our Verified Contribution

1. **Universal Constant-Acceleration Intercept Bound proving that for non-negative initial position `x0`, velocity `v0`, acceleration `a`, and horizon `t1 <= t2`, exact twice-displacement `2*x0 + 2*v0*t + a*(t*t)` is monotone non-decreasing in horizon `t` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PEACH Fast Accelerating-Object Kinematic Intercept Monotonicity) (Python `0/0/0`, `a74205913724e950`):** exact-Q/integer verification.
