# KPG: Kalman Policy Gradient: Constructive Lean 4 Universal scalar Kalman posterior-variance contraction theorem (`P_post = P * R / (P + R)`)

- **Original Paper:** Hossein Abdi, Parsa Ghezelbash, Angelo Cangelosi, Mingfei Sun, [arXiv:2612.03626](https://arxiv.org/abs/2612.03626)
- **Date (UTC):** 2026-12-03T22:41:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81e8816b04a5305f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kalman_pg_var.py`](src/verify_kalman_pg_var.py), [`lean/KalmanPgVar.lean`](lean/KalmanPgVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hossein Abdi, Parsa Ghezelbash, Angelo Cangelosi, Mingfei Sun ([arXiv:2612.03626](https://arxiv.org/abs/2612.03626), *KPG: Kalman Policy Gradient*) study KPG: Kalman Policy Gradient.

## Our Verified Contribution

1. **Universal scalar Kalman posterior-variance contraction theorem (`P_post = P * R / (P + R)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kalman Policy Gradient (`KPG`): Exact Posterior-Variance Contraction Theorem) (Python `0/0/0`, `81e8816b04a5305f`):** exact-Q/integer verification.
