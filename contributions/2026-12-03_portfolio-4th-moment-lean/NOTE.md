# Uniform Estimation of Portfolio Fourth Moments in a Basis of Sign Symmetry: Constructive Lean 4 Universal Sign-Symmetry 4th-Moment Exact Quadratic-Form Collapse (All Odd Cross-Terms Cancel)

- **Original Paper:** Xiaoyu Li, Zhizhou Sha, Shuozhe Li, [arXiv:2612.01061](https://arxiv.org/abs/2612.01061)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8750dc0cee4c84eb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_portfolio_4th_moment.py`](src/verify_portfolio_4th_moment.py), [`lean/Portfolio4thMoment.lean`](lean/Portfolio4thMoment.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyu Li, Zhizhou Sha, Shuozhe Li ([arXiv:2612.01061](https://arxiv.org/abs/2612.01061), *Uniform Estimation of Portfolio Fourth Moments in a Basis of Sign Symmetry*) reduce uniform fourth-moment tensor estimation to an O(n^2 T) matrix problem in a sign-symmetric basis, matching minimax lower bounds.

## Our Verified Contribution

1. **Universal Sign-Symmetry 4th-Moment Exact Quadratic-Form Collapse (All Odd Cross-Terms Cancel) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rademacher Sign-Symmetric Fourth-Moment Audit (Python `0/0/0`, `8750dc0cee4c84eb`):** exact-Q/integer verification.
