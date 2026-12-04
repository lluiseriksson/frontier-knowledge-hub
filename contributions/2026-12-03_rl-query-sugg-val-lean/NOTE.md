# Personalized Query Suggestion via Reinforcement Learning with a Production Search Engine in the Loop: Constructive Lean 4 Universal clickbait-rejection criterion proving a high-value query `(ctrB, valB)` beats clickbait `(ctrA, 0)` under joint reward `w1*ctr + w2*val` IFF `w1*(ctrA - ctrB) < w2*valB`

- **Original Paper:** Nayoung Choi, Xiaokai Wei, Shengjian Chen, Vincent Su, Jinho D. Choi, [arXiv:2612.02013](https://arxiv.org/abs/2612.02013)
- **Date (UTC):** 2026-12-04T02:34:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d811afa7bc91ee5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rl_query_sugg_val.py`](src/verify_rl_query_sugg_val.py), [`lean/RlQuerySuggVal.lean`](lean/RlQuerySuggVal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nayoung Choi, Xiaokai Wei, Shengjian Chen, Vincent Su, Jinho D. Choi ([arXiv:2612.02013](https://arxiv.org/abs/2612.02013), *Personalized Query Suggestion via Reinforcement Learning with a Production Search Engine in the Loop*) study Personalized Query Suggestion via Reinforcement Learning with a Production Search Engine in the Loop.

## Our Verified Contribution

1. **Universal clickbait-rejection criterion proving a high-value query `(ctrB, valB)` beats clickbait `(ctrA, 0)` under joint reward `w1*ctr + w2*val` IFF `w1*(ctrA - ctrB) < w2*valB` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Production Search-in-the-Loop RL Query Suggestion Value Dominance) (Python `0/0/0`, `4d811afa7bc91ee5`):** exact-Q/integer verification.
