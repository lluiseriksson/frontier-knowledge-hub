# Sweep #7226 — A Bayesian Approach to Prioritizing the Follow-Up of Near-Earth Objects: Constructive Lean 4 Universal NEO Triage Partition proving partitioning `tot` newly discovered NEO candidates into high-value immediate follow-up `1 <= nPri` and deferred queue `nDef` (`nPri + nDef = tot`) satisfies `nDef < tot` and `tot - nPri = nDef`. (`arXiv:2611.34790`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Devanshi Singh, Mario Jurić, Željko Ivezić ([arXiv:2611.34790](https://arxiv.org/abs/2611.34790))
- **Contribution:** `contributions/2026-12-04_neo-bayes-fup-lean` (#6964)
- **Verification:** Python `0/0/0` (`62016c8040d2fc81`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal NEO Triage Partition proving partitioning `tot` newly discovered NEO candidates into high-value immediate follow-up `1 <= nPri` and deferred queue `nDef` (`nPri + nDef = tot`) satisfies `nDef < tot` and `tot - nPri = nDef`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Bayesian Near-Earth-Object Follow-Up Scheduling Priority Partition) (`0/0/0`):** exact arithmetic audit (`62016c8040d2fc81`).
