# QUEST: Q-Learning for Uncertainty-Guided Efficient Search Teams: Constructive Lean 4 Universal Search-Grid Coverage Conservation proving explored cells `cExp` plus remaining high-uncertainty cells `cUnexp` (`cExp + cUnexp = cTot`) satisfy `cExp <= cTot ∧ cTot - cExp = cUnexp`

- **Original Paper:** Arsh Verma, Tejus Gupta, Jeff Schneider, [arXiv:2612.04948](https://arxiv.org/abs/2612.04948)
- **Date (UTC):** 2026-12-04T18:59:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`839c7c4d13a32360`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quest_search_ql.py`](src/verify_quest_search_ql.py), [`lean/QuestSearchQl.lean`](lean/QuestSearchQl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arsh Verma, Tejus Gupta, Jeff Schneider ([arXiv:2612.04948](https://arxiv.org/abs/2612.04948), *QUEST: Q-Learning for Uncertainty-Guided Efficient Search Teams*) study QUEST: Q-Learning for Uncertainty-Guided Efficient Search Teams.

## Our Verified Contribution

1. **Universal Search-Grid Coverage Conservation proving explored cells `cExp` plus remaining high-uncertainty cells `cUnexp` (`cExp + cUnexp = cTot`) satisfy `cExp <= cTot ∧ cTot - cExp = cUnexp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (QUEST Multi-Robot Uncertainty-Guided Search Coverage Conservation) (Python `0/0/0`, `839c7c4d13a32360`):** exact-Q/integer verification.
