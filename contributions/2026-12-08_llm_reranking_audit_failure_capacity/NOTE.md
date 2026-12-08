# Detection Is Not Protection: What Public Audits Certify After LLM Reranking (`arXiv:2612.11532`)

- **Cycle:** `#2042` | **Contrib:** `#18553` | **Sweep:** `#20049`
- **Opportunity ID:** `OPP-2026-12-08-20079`
- **Domain:** `AI Safety Auditing & Linear Programming Fibers (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_llm_reranking_audit_failure_capacity.py`](./verify_llm_reranking_audit_failure_capacity.py) — `CHECKS=20`, `OVERALL: ALL PASS`, `CERT_SHA256=e51ccebd0320be5ee2483be8a606729a10775068ae9f8a7e7cadd15b40c5be4d`
- **Lean 4.36.0 Module:** [`lean/LlmRerankingAuditFailureCapacity.lean`](./lean/LlmRerankingAuditFailureCapacity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Hall failure-capacity criterion rho(S) <= |Gamma_0(S)|/n => L_T = 0, odd-pool AUC = 1 - 1/(2m+2) separation, and basic endpoint sparsity <= rank(Psi).

- Verified 20 exact-Q Hall failure-capacity saturation witnesses, calibrated AUC separation sequences, and basic LP endpoint bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including poolSize_odd, auc_below_unit_gap, and fc_hall_slack_nonneg (ALL_ZERO_BAD)
