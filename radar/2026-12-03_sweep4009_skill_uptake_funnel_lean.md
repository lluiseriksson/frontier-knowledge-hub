# Sweep #4009 — From Availability to Utility: Auditing Skill Uptake and Conversion in LLM Agents: Constructive Lean 4 Universal skill-conversion funnel bound proving whenever successful conversions do not exceed invoked skills (`nConv <= nUp`) and invoked skills do not exceed available skills (`nUp <= nAvail`), drop-offs across both funnel stages sum exactly to total unrealized availability (`(nAvail - nUp) + (nUp - nConv) = nAvail - nConv`) (`arXiv:2612.01715`)

- **Date (UTC):** 2026-12-04T09:44:55Z
- **Original author(s):** Penghao Jiang, Jiayi Li, Jiaojiao Jiang, Yulei Sui, Xiao Cheng ([arXiv:2612.01715](https://arxiv.org/abs/2612.01715))
- **Contribution:** `contributions/2026-12-04_skill-uptake-funnel-lean` (#3909)
- **Verification:** Python `0/0/0` (`c2df9b7330523cf9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal skill-conversion funnel bound proving whenever successful conversions do not exceed invoked skills (`nConv <= nUp`) and invoked skills do not exceed available skills (`nUp <= nAvail`), drop-offs across both funnel stages sum exactly to total unrealized availability (`(nAvail - nUp) + (nUp - nConv) = nAvail - nConv`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LLM-Agent Skill Availability-Uptake-Conversion Funnel Bound) (`0/0/0`):** exact arithmetic audit (`c2df9b7330523cf9`).
