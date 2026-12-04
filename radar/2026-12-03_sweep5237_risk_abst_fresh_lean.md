# Sweep #5237 — Risk-Aware Decision-Making in LLM Agents: Evaluating Abstention, Verification, and Evidence Freshness: Constructive Lean 4 Universal Selective-Abstention Conservation proving queries `nTot` partitioned into correct answers `nCorr`, safe abstentions `nAbst`, and wrong answers `nWrong` (`nCorr + nAbst + nWrong = nTot`) satisfy `nCorr + nWrong <= nTot ∧ nTot - (nCorr + nWrong) = nAbst` (`arXiv:2612.05236`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Hamed Razavi ([arXiv:2612.05236](https://arxiv.org/abs/2612.05236))
- **Contribution:** `contributions/2026-12-04_risk-abst-fresh-lean` (#5073)
- **Verification:** Python `0/0/0` (`ab42a1f20b23b5dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Selective-Abstention Conservation proving queries `nTot` partitioned into correct answers `nCorr`, safe abstentions `nAbst`, and wrong answers `nWrong` (`nCorr + nAbst + nWrong = nTot`) satisfy `nCorr + nWrong <= nTot ∧ nTot - (nCorr + nWrong) = nAbst` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Risk-Aware LLM Agent Selective-Abstention Outcome Conservation) (`0/0/0`):** exact arithmetic audit (`ab42a1f20b23b5dd`).
