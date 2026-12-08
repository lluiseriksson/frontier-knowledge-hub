# AgentCR: Self-Improving Agentic Recommendation by Evolving Decision Competence (`arXiv:2612.11277`)

- **Cycle:** `#2249` | **Contrib:** `#19185` | **Sweep:** `#21146`
- **Opportunity ID:** `OPP-2026-12-08-21176`
- **Domain:** `Agentic Recommendation & Permutation Combinatorics (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_agentcr_kendall_promotion.py`](./verify_agentcr_kendall_promotion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0fb44afa6778e84c1197ca1def0aaabacc43723ac45629aaeeeaa4c1f71ac757`
- **Lean 4.36.0 Module:** [`lean/AgentcrKendallPromotion.lean`](./lean/AgentcrKendallPromotion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies prior-preserving Kendall-tau promotion optimality D_K(pi_tilde, C) = rank(y) and reversal-duality conservation D_K + D_K_rev = n(n-1)/2.

- Verified 3 exact permutation rankings confirming D_K(promoted, C) = y_idx and exact Kendall-tau reversal conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including maxInvsDouble_step, maxInvsDouble_mono, and promoSlack_conservation (ALL_ZERO_BAD)
