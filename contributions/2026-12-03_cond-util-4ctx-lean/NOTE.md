# A Counterexample to Conditional Utility Dominance under Marginal Policy Consistency: Constructive Lean 4 Universal 4-context counterexample family proving for any positive contrast `1 <= a`, utilities `(2a,0), (0,2a), (2a,0), (0,2a)` have identical marginal means `4 * a` on both actions (exact marginal consistency with constant predictor `a`), yet comparator-vs-induced utility gap equals `8 * a > 0`

- **Original Paper:** Ao Li (Australian Institute for Machine Learning, Adelaide University, Adelaide, Australia), Weitong Chen (Australian Institute for Machine Learning, Adelaide University, [arXiv:2612.03174](https://arxiv.org/abs/2612.03174)
- **Date (UTC):** 2026-12-04T04:51:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1670abd55825cd4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cond_util_4ctx.py`](src/verify_cond_util_4ctx.py), [`lean/CondUtil4ctx.lean`](lean/CondUtil4ctx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ao Li (Australian Institute for Machine Learning, Adelaide University, Adelaide, Australia), Weitong Chen (Australian Institute for Machine Learning, Adelaide University ([arXiv:2612.03174](https://arxiv.org/abs/2612.03174), *A Counterexample to Conditional Utility Dominance under Marginal Policy Consistency*) study A Counterexample to Conditional Utility Dominance under Marginal Policy Consistency.

## Our Verified Contribution

1. **Universal 4-context counterexample family proving for any positive contrast `1 <= a`, utilities `(2a,0), (0,2a), (2a,0), (0,2a)` have identical marginal means `4 * a` on both actions (exact marginal consistency with constant predictor `a`), yet comparator-vs-induced utility gap equals `8 * a > 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Four-Context Two-Action Counterexample to Conditional Utility Dominance) (Python `0/0/0`, `1670abd55825cd4b`):** exact-Q/integer verification.
