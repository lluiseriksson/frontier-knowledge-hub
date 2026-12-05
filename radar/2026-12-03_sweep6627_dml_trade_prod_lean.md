# Sweep #6627 — From National Outcomes to Product-Level Indicators: Debiased Machine Learning with International Trade Data: Constructive Lean 4 Universal Bilateral Trade-Balance Identity proving product-level exports `expV` and imports `impV` satisfy `min expV impV + Int.natAbs ((expV : Int) - (impV : Int)) = max expV impV`, achieving balanced intra-industry trade iff `expV = impV`. (`arXiv:2612.05850`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Quinten De Wettinck ([arXiv:2612.05850](https://arxiv.org/abs/2612.05850))
- **Contribution:** `contributions/2026-12-04_dml-trade-prod-lean` (#6366)
- **Verification:** Python `0/0/0` (`e731575ee028c6ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bilateral Trade-Balance Identity proving product-level exports `expV` and imports `impV` satisfy `min expV impV + Int.natAbs ((expV : Int) - (impV : Int)) = max expV impV`, achieving balanced intra-industry trade iff `expV = impV`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (International-Trade Product-Level Export-Import Balance Identity) (`0/0/0`):** exact arithmetic audit (`e731575ee028c6ff`).
