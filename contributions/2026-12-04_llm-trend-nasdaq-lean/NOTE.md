# Do Large Language Models Chase Trends? Evidence from Look-Ahead-Free Daily Forecasts of the Nasdaq-100: Constructive Lean 4 Universal Look-Ahead-Free Causal Order proving that when every prompt-context timestamp `tInfo` respects decision cutoff `tInfo <= tCut` and target settlement satisfies `tCut < tTgt`, strict non-anticipativity `tInfo < tTgt ∧ tTgt - tInfo >= 1` holds unconditionally

- **Original Paper:** Yujing Liu, [arXiv:2612.04972](https://arxiv.org/abs/2612.04972)
- **Date (UTC):** 2026-12-04T18:59:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f1e5e47cb22b50f0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_trend_nasdaq.py`](src/verify_llm_trend_nasdaq.py), [`lean/LlmTrendNasdaq.lean`](lean/LlmTrendNasdaq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yujing Liu ([arXiv:2612.04972](https://arxiv.org/abs/2612.04972), *Do Large Language Models Chase Trends? Evidence from Look-Ahead-Free Daily Forecasts of the Nasdaq-100*) study Do Large Language Models Chase Trends? Evidence from Look-Ahead-Free Daily Forecasts of the Nasdaq-100.

## Our Verified Contribution

1. **Universal Look-Ahead-Free Causal Order proving that when every prompt-context timestamp `tInfo` respects decision cutoff `tInfo <= tCut` and target settlement satisfies `tCut < tTgt`, strict non-anticipativity `tInfo < tTgt ∧ tTgt - tInfo >= 1` holds unconditionally (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Look-Ahead-Free Daily Financial Forecasting Strict Causal-Information Order) (Python `0/0/0`, `f1e5e47cb22b50f0`):** exact-Q/integer verification.
