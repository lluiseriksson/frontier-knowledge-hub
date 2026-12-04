# Exact Error Propagation and Paired Geometric Attribution in Ordered Quaternion Product Trees: Constructive Lean 4 Universal Quaternion Squared-Norm Scaling Identity proving `qNormSq (k * w) (k * x) (k * y) (k * z) = (k * k) * qNormSq w x y z` and non-negativity `0 <= qNormSq w x y z` over `Int`

- **Original Paper:** Rubin Zhang, Ning Zhang, [arXiv:2612.04813](https://arxiv.org/abs/2612.04813)
- **Date (UTC):** 2026-12-04T18:59:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a74e41132ede3615`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quat_prod_err.py`](src/verify_quat_prod_err.py), [`lean/QuatProdErr.lean`](lean/QuatProdErr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rubin Zhang, Ning Zhang ([arXiv:2612.04813](https://arxiv.org/abs/2612.04813), *Exact Error Propagation and Paired Geometric Attribution in Ordered Quaternion Product Trees*) study Exact Error Propagation and Paired Geometric Attribution in Ordered Quaternion Product Trees.

## Our Verified Contribution

1. **Universal Quaternion Squared-Norm Scaling Identity proving `qNormSq (k * w) (k * x) (k * y) (k * z) = (k * k) * qNormSq w x y z` and non-negativity `0 <= qNormSq w x y z` over `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Ordered Quaternion Product Tree Norm-Scaling and Four-Square Identity) (Python `0/0/0`, `a74e41132ede3615`):** exact-Q/integer verification.
