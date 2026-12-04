# Select Sentences, Not Reasoning Chains: Efficient Evidence Completion via Selective Feedback Retrieval: Constructive Lean 4 Universal quadratic encoder-cost savings identity proving sentence selection (`s <= c`) saves exact `(c - s) * (2*q + c + s)` pairwise attention ops over full reasoning-chain expansion

- **Original Paper:** Hui Huang, Haotian Zhu, Velcin Julien, [arXiv:2612.02064](https://arxiv.org/abs/2612.02064)
- **Date (UTC):** 2026-12-04T02:34:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1ff86ed292bd930f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sfr_sentence_budget.py`](src/verify_sfr_sentence_budget.py), [`lean/SfrSentenceBudget.lean`](lean/SfrSentenceBudget.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hui Huang, Haotian Zhu, Velcin Julien ([arXiv:2612.02064](https://arxiv.org/abs/2612.02064), *Select Sentences, Not Reasoning Chains: Efficient Evidence Completion via Selective Feedback Retrieval*) study Select Sentences, Not Reasoning Chains: Efficient Evidence Completion via Selective Feedback Retrieval.

## Our Verified Contribution

1. **Universal quadratic encoder-cost savings identity proving sentence selection (`s <= c`) saves exact `(c - s) * (2*q + c + s)` pairwise attention ops over full reasoning-chain expansion (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Selective Sentence Feedback Retrieval Quadratic Token-Budget Savings) (Python `0/0/0`, `1ff86ed292bd930f`):** exact-Q/integer verification.
