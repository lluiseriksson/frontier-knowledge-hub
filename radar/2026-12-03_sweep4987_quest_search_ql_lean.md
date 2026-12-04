# Sweep #4987 — QUEST: Q-Learning for Uncertainty-Guided Efficient Search Teams: Constructive Lean 4 Universal Search-Grid Coverage Conservation proving explored cells `cExp` plus remaining high-uncertainty cells `cUnexp` (`cExp + cUnexp = cTot`) satisfy `cExp <= cTot ∧ cTot - cExp = cUnexp` (`arXiv:2612.04948`)

- **Date (UTC):** 2026-12-04T18:59:47Z
- **Original author(s):** Arsh Verma, Tejus Gupta, Jeff Schneider ([arXiv:2612.04948](https://arxiv.org/abs/2612.04948))
- **Contribution:** `contributions/2026-12-04_quest-search-ql-lean` (#4841)
- **Verification:** Python `0/0/0` (`839c7c4d13a32360`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Search-Grid Coverage Conservation proving explored cells `cExp` plus remaining high-uncertainty cells `cUnexp` (`cExp + cUnexp = cTot`) satisfy `cExp <= cTot ∧ cTot - cExp = cUnexp` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (QUEST Multi-Robot Uncertainty-Guided Search Coverage Conservation) (`0/0/0`):** exact arithmetic audit (`839c7c4d13a32360`).
