# MME-IS: Marginal mean estimation via importance sampling: Constructive Lean 4 Universal Two-Weight Kish ESS Lower Bound proving for any two positive importance weights `1 <= w1, w2`, the squared total weight `(w1 + w2)^2` strictly exceeds sum of squares `w1^2 + w2^2` (`w1 * w1 + w2 * w2 < (w1 + w2) * (w1 + w2)`, ensuring `ESS > 1`) with exact cross-term `2 * (w1 * w2)`.

- **Original Paper:** Tianyu Zhan, Yihua Gu, [arXiv:2612.05479](https://arxiv.org/abs/2612.05479)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bff04819a1de9958`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mme_imp_samp.py`](src/verify_mme_imp_samp.py), [`lean/MmeImpSamp.lean`](lean/MmeImpSamp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tianyu Zhan, Yihua Gu ([arXiv:2612.05479](https://arxiv.org/abs/2612.05479), *MME-IS: Marginal mean estimation via importance sampling*) study MME-IS: Marginal mean estimation via importance sampling.

## Our Verified Contribution

1. **Universal Two-Weight Kish ESS Lower Bound proving for any two positive importance weights `1 <= w1, w2`, the squared total weight `(w1 + w2)^2` strictly exceeds sum of squares `w1^2 + w2^2` (`w1 * w1 + w2 * w2 < (w1 + w2) * (w1 + w2)`, ensuring `ESS > 1`) with exact cross-term `2 * (w1 * w2)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Importance-Sampling Kish Effective-Sample-Size Strict Positivity Bound) (Python `0/0/0`, `bff04819a1de9958`):** exact-Q/integer verification.
