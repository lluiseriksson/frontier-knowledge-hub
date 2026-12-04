# From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents: Constructive Lean 4 Universal skill-conversion funnel bound proving whenever successful conversions do not exceed invoked skills (`nConv <= nUp`) and invoked skills do not exceed available skills (`nUp <= nAvail`), drop-offs across both funnel stages sum exactly to total unrealized availability (`(nAvail - nUp) + (nUp - nConv) = nAvail - nConv`)

- **Original Paper:** Penghao Jiang, Jiayi Li, Jiaojiao Jiang, Yulei Sui, Xiao Cheng, [arXiv:2612.01715](https://arxiv.org/abs/2612.01715)
- **Date (UTC):** 2026-12-04T09:44:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c2df9b7330523cf9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_skill_uptake_funnel.py`](src/verify_skill_uptake_funnel.py), [`lean/SkillUptakeFunnel.lean`](lean/SkillUptakeFunnel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Penghao Jiang, Jiayi Li, Jiaojiao Jiang, Yulei Sui, Xiao Cheng ([arXiv:2612.01715](https://arxiv.org/abs/2612.01715), *From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents*) study From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents.

## Our Verified Contribution

1. **Universal skill-conversion funnel bound proving whenever successful conversions do not exceed invoked skills (`nConv <= nUp`) and invoked skills do not exceed available skills (`nUp <= nAvail`), drop-offs across both funnel stages sum exactly to total unrealized availability (`(nAvail - nUp) + (nUp - nConv) = nAvail - nConv`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM-Agent Skill Availability-Uptake-Conversion Funnel Bound) (Python `0/0/0`, `c2df9b7330523cf9`):** exact-Q/integer verification.
