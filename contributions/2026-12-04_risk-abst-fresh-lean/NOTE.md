# Risk-Aware Decision-Making in LLM Agents: Evaluating Abstention, Verification, and Evidence Freshness: Constructive Lean 4 Universal Selective-Abstention Conservation proving queries `nTot` partitioned into correct answers `nCorr`, safe abstentions `nAbst`, and wrong answers `nWrong` (`nCorr + nAbst + nWrong = nTot`) satisfy `nCorr + nWrong <= nTot ∧ nTot - (nCorr + nWrong) = nAbst`

- **Original Paper:** Hamed Razavi, [arXiv:2612.05236](https://arxiv.org/abs/2612.05236)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab42a1f20b23b5dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_risk_abst_fresh.py`](src/verify_risk_abst_fresh.py), [`lean/RiskAbstFresh.lean`](lean/RiskAbstFresh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hamed Razavi ([arXiv:2612.05236](https://arxiv.org/abs/2612.05236), *Risk-Aware Decision-Making in LLM Agents: Evaluating Abstention, Verification, and Evidence Freshness*) study Risk-Aware Decision-Making in LLM Agents: Evaluating Abstention, Verification, and Evidence Freshness.

## Our Verified Contribution

1. **Universal Selective-Abstention Conservation proving queries `nTot` partitioned into correct answers `nCorr`, safe abstentions `nAbst`, and wrong answers `nWrong` (`nCorr + nAbst + nWrong = nTot`) satisfy `nCorr + nWrong <= nTot ∧ nTot - (nCorr + nWrong) = nAbst` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Risk-Aware LLM Agent Selective-Abstention Outcome Conservation) (Python `0/0/0`, `ab42a1f20b23b5dd`):** exact-Q/integer verification.
