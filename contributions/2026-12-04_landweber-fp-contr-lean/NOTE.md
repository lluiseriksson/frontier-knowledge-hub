# Data-Driven Imaging as Fixed-Point Feasibility Problem: A Unified Projected Landweber Method with Convergence Guarantees: Constructive Lean 4 Universal contraction-step decay proving for contraction numerator `p < q` and positive residual `1 <= e`, scaled next residual `p * e` is strictly below `q * e` (`p * e < q * e`)

- **Original Paper:** Shuchang Zhang, Kangkang Deng, Xianchen Zhou, Yaoyun Zeng, Hongxia Wang, [arXiv:2612.00861](https://arxiv.org/abs/2612.00861)
- **Date (UTC):** 2026-12-04T12:05:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`174beb0db539bcd9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_landweber_fp_contr.py`](src/verify_landweber_fp_contr.py), [`lean/LandweberFpContr.lean`](lean/LandweberFpContr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuchang Zhang, Kangkang Deng, Xianchen Zhou, Yaoyun Zeng, Hongxia Wang ([arXiv:2612.00861](https://arxiv.org/abs/2612.00861), *Data-Driven Imaging as Fixed-Point Feasibility Problem: A Unified Projected Landweber Method with Convergence Guarantees*) study Data-Driven Imaging as Fixed-Point Feasibility Problem: A Unified Projected Landweber Method with Convergence Guarantees.

## Our Verified Contribution

1. **Universal contraction-step decay proving for contraction numerator `p < q` and positive residual `1 <= e`, scaled next residual `p * e` is strictly below `q * e` (`p * e < q * e`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Projected Landweber Fixed-Point Strict-Contraction Decay) (Python `0/0/0`, `174beb0db539bcd9`):** exact-Q/integer verification.
