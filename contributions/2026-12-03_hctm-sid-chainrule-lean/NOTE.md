# Hierarchical Conditional Transition Memory for Generative Recommendation: Constructive Lean 4 Universal chain-rule probability contraction proving refining a coarse SID prefix by conditional transition `p2 / d <= 1` never increases joint probability (`p1 * p2 <= p1 * d`)

- **Original Paper:** Mingjia Yin, Hao Wang, Xinrui Miao, Luankang Zhang, Yawen Li, Feijiang Li, [arXiv:2612.03251](https://arxiv.org/abs/2612.03251)
- **Date (UTC):** 2026-12-04T02:34:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd4223fa4f18e606`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hctm_sid_chainrule.py`](src/verify_hctm_sid_chainrule.py), [`lean/HctmSidChainrule.lean`](lean/HctmSidChainrule.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingjia Yin, Hao Wang, Xinrui Miao, Luankang Zhang, Yawen Li, Feijiang Li ([arXiv:2612.03251](https://arxiv.org/abs/2612.03251), *Hierarchical Conditional Transition Memory for Generative Recommendation*) study Hierarchical Conditional Transition Memory for Generative Recommendation.

## Our Verified Contribution

1. **Universal chain-rule probability contraction proving refining a coarse SID prefix by conditional transition `p2 / d <= 1` never increases joint probability (`p1 * p2 <= p1 * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hierarchical Conditional Transition Memory Probability Monotonicity) (Python `0/0/0`, `cd4223fa4f18e606`):** exact-Q/integer verification.
