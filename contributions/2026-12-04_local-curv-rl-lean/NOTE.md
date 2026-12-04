# LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization: Constructive Lean 4 Universal Local-Curvature KL Surrogate Non-Negativity proving for non-negative curvature `0 <= h` and any logit shift `dl : Int`, `0 <= h * (dl * dl)`

- **Original Paper:** Yingxiao Huo, Yihe Zhou, Adrian Mircea Nenu, Wendelin Böhmer, Mingfei Sun, [arXiv:2612.04462](https://arxiv.org/abs/2612.04462)
- **Date (UTC):** 2026-12-04T18:58:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`060ef16c6f56e3c2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_local_curv_rl.py`](src/verify_local_curv_rl.py), [`lean/LocalCurvRl.lean`](lean/LocalCurvRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yingxiao Huo, Yihe Zhou, Adrian Mircea Nenu, Wendelin Böhmer, Mingfei Sun ([arXiv:2612.04462](https://arxiv.org/abs/2612.04462), *LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization*) study LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization.

## Our Verified Contribution

1. **Universal Local-Curvature KL Surrogate Non-Negativity proving for non-negative curvature `0 <= h` and any logit shift `dl : Int`, `0 <= h * (dl * dl)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LOCAL Curvature-Weighted Advantage Logit Quadratic Non-Negativity) (Python `0/0/0`, `060ef16c6f56e3c2`):** exact-Q/integer verification.
