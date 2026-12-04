# Symbolic Knowledge Distillation for Auditable Credit Scoring at GXS Bank: Constructive Lean 4 Universal Auditable-Scorecard Monotonicity proving for non-negative credit weights `w1, w2` and improved borrower features `x1 <= x1'` and `x2 <= x2'`, the distilled linear-symbolic credit score strictly preserves monotonicity `w1 * x1 + w2 * x2 <= w1 * x1' + w2 * x2'`

- **Original Paper:** Yihang Zhang, Arif Nurhidayat, Tianhui Tan, Xifeng Ruan, Haojin Zhai, Geraldine Wong, Ke-Wei Huang, [arXiv:2612.05081](https://arxiv.org/abs/2612.05081)
- **Date (UTC):** 2026-12-04T19:00:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e90433b247febb6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gxs_credit_dist.py`](src/verify_gxs_credit_dist.py), [`lean/GxsCreditDist.lean`](lean/GxsCreditDist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yihang Zhang, Arif Nurhidayat, Tianhui Tan, Xifeng Ruan, Haojin Zhai, Geraldine Wong, Ke-Wei Huang ([arXiv:2612.05081](https://arxiv.org/abs/2612.05081), *Symbolic Knowledge Distillation for Auditable Credit Scoring at GXS Bank*) study Symbolic Knowledge Distillation for Auditable Credit Scoring at GXS Bank.

## Our Verified Contribution

1. **Universal Auditable-Scorecard Monotonicity proving for non-negative credit weights `w1, w2` and improved borrower features `x1 <= x1'` and `x2 <= x2'`, the distilled linear-symbolic credit score strictly preserves monotonicity `w1 * x1 + w2 * x2 <= w1 * x1' + w2 * x2'` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Auditable Symbolic Credit-Scoring Feature-Monotonicity Guarantee) (Python `0/0/0`, `2e90433b247febb6`):** exact-Q/integer verification.
