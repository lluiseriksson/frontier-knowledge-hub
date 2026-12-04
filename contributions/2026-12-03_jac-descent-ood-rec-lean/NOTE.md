# Safe Recovery from Uncertainty for Learned Robot Policies using Jacobian Descent: Constructive Lean 4 Universal 3-step uncertainty descent telescoping theorem proving nonnegative step decreases `d1, d2, d3` reduce initial OOD uncertainty `u0` monotonically to `u0 - (d1 + d2 + d3) <= u0`

- **Original Paper:** Wilbert Peter Empleo, Angel Manuel Montejo Quesada, Chengyandan Shen, I\~nigo Iturrate, [arXiv:2612.03427](https://arxiv.org/abs/2612.03427)
- **Date (UTC):** 2026-12-04T02:34:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32322646fcc3d27a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jac_descent_ood_rec.py`](src/verify_jac_descent_ood_rec.py), [`lean/JacDescentOodRec.lean`](lean/JacDescentOodRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wilbert Peter Empleo, Angel Manuel Montejo Quesada, Chengyandan Shen, I\~nigo Iturrate ([arXiv:2612.03427](https://arxiv.org/abs/2612.03427), *Safe Recovery from Uncertainty for Learned Robot Policies using Jacobian Descent*) study Safe Recovery from Uncertainty for Learned Robot Policies using Jacobian Descent.

## Our Verified Contribution

1. **Universal 3-step uncertainty descent telescoping theorem proving nonnegative step decreases `d1, d2, d3` reduce initial OOD uncertainty `u0` monotonically to `u0 - (d1 + d2 + d3) <= u0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Jacobian-Descent OOD Robot Uncertainty Telescoping Reduction) (Python `0/0/0`, `32322646fcc3d27a`):** exact-Q/integer verification.
