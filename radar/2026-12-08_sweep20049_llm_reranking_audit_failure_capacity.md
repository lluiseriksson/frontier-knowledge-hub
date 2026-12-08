# Sweep #20049 — Detection Is Not Protection: What Public Audits Certify After LLM Reranking (`arXiv:2612.11532`, Cycle #2042)

- **Date:** 2026-12-08
- **Paper:** *Detection Is Not Protection: What Public Audits Certify After LLM Reranking*, `arXiv:2612.11532` (`AI Safety Auditing & Linear Programming Fibers (cs.LG)`)
- **Contribution:** [#18553 — `contributions/2026-12-08_llm_reranking_audit_failure_capacity/NOTE.md`](../contributions/2026-12-08_llm_reranking_audit_failure_capacity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20079` | **Verifier SHA-256:** `e51ccebd0320be5ee2483be8a606729a10775068ae9f8a7e7cadd15b40c5be4d`
- **Verification:** **CLEAN PASS** — `python -W error verify_llm_reranking_audit_failure_capacity.py` -> `CHECKS=20`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LlmRerankingAuditFailureCapacity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 20 exact-Q Hall failure-capacity saturation witnesses, calibrated AUC separation sequences, and basic LP endpoint bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including poolSize_odd, auc_below_unit_gap, and fc_hall_slack_nonneg (ALL_ZERO_BAD)
