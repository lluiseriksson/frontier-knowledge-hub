# Extending Difference-in-Means Activation Steering with Reference Points and Covariance Structure: Constructive Lean 4 Universal reference-centering invariance proving shifting both positive and negative concept means by any reference point `ref` preserves their exact steering direction (`(mPos - ref) - (mNeg - ref) = mPos - mNeg`)

- **Original Paper:** Keiji Inoue, Chansu Han, Yoshinari Takeishi, Takeshi Takahashi, Jun'ichi Takeuchi, [arXiv:2612.00787](https://arxiv.org/abs/2612.00787)
- **Date (UTC):** 2026-12-04T12:05:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`055ee3406c7c3a93`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dim_steer_cov_vec.py`](src/verify_dim_steer_cov_vec.py), [`lean/DimSteerCovVec.lean`](lean/DimSteerCovVec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keiji Inoue, Chansu Han, Yoshinari Takeishi, Takeshi Takahashi, Jun'ichi Takeuchi ([arXiv:2612.00787](https://arxiv.org/abs/2612.00787), *Extending Difference-in-Means Activation Steering with Reference Points and Covariance Structure*) study Extending Difference-in-Means Activation Steering with Reference Points and Covariance Structure.

## Our Verified Contribution

1. **Universal reference-centering invariance proving shifting both positive and negative concept means by any reference point `ref` preserves their exact steering direction (`(mPos - ref) - (mNeg - ref) = mPos - mNeg`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Difference-in-Means Activation-Steering Reference-Point Translation Invariance) (Python `0/0/0`, `055ee3406c7c3a93`):** exact-Q/integer verification.
