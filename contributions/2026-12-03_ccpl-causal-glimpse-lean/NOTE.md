# CCPL: Continuous Causal Predictive Learning for Spatially Queryable Visual Representations: Constructive Lean 4 Universal causal-observer monotonicity proving that integrating `k` additional sequential local glimpses after `t` past glimpses yields monotone history length `t <= t + k` with exact causal increment `(t + k) - t = k`

- **Original Paper:** Changho Choi, Jangha Lee, Sung Ju Lee, Jaeyoon Jung, June Young Yi, Minho Luke Kim, [arXiv:2612.03985](https://arxiv.org/abs/2612.03985)
- **Date (UTC):** 2026-12-04T04:50:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2f7bd81066e18f84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ccpl_causal_glimpse.py`](src/verify_ccpl_causal_glimpse.py), [`lean/CcplCausalGlimpse.lean`](lean/CcplCausalGlimpse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Changho Choi, Jangha Lee, Sung Ju Lee, Jaeyoon Jung, June Young Yi, Minho Luke Kim ([arXiv:2612.03985](https://arxiv.org/abs/2612.03985), *CCPL: Continuous Causal Predictive Learning for Spatially Queryable Visual Representations*) study CCPL: Continuous Causal Predictive Learning for Spatially Queryable Visual Representations.

## Our Verified Contribution

1. **Universal causal-observer monotonicity proving that integrating `k` additional sequential local glimpses after `t` past glimpses yields monotone history length `t <= t + k` with exact causal increment `(t + k) - t = k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CCPL Continuous Causal Predictive Learning Glimpse-History Accumulation Identity) (Python `0/0/0`, `2f7bd81066e18f84`):** exact-Q/integer verification.
