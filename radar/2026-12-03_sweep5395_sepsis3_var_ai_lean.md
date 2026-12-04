# Sweep #5395 — Implementation Variability Makes Sepsis-3 an Inconsistent Measuring Model for Early AI Prediction on Clinical Data: Constructive Lean 4 Universal Sepsis-3 Label-Inconsistency Accounting proving ICU patient stays `nTot` partitioned into cross-implementation agreed labels `nAgree` and discordant labels `nDisag >= 1` (`nAgree + nDisag = nTot`) enforce strict label disagreement `nAgree < nTot ∧ nTot - nAgree = nDisag` (`arXiv:2612.05538`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Jan Mackensen, Michael Staniek, Yutong He, Verena Schneider-Lindner, Stefan Riezler ([arXiv:2612.05538](https://arxiv.org/abs/2612.05538))
- **Contribution:** `contributions/2026-12-04_sepsis3-var-ai-lean` (#5231)
- **Verification:** Python `0/0/0` (`4972463beab3624e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Sepsis-3 Label-Inconsistency Accounting proving ICU patient stays `nTot` partitioned into cross-implementation agreed labels `nAgree` and discordant labels `nDisag >= 1` (`nAgree + nDisag = nTot`) enforce strict label disagreement `nAgree < nTot ∧ nTot - nAgree = nDisag` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sepsis-3 Implementation-Variability Clinical Cohort Disagreement Bound) (`0/0/0`):** exact arithmetic audit (`4972463beab3624e`).
