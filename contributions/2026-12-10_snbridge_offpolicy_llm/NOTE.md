# SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization (`arXiv:2612.08480`)

- **Cycle:** `#3295` | **Contrib:** `#25880` | **Sweep:** `#28866`
- **Opportunity ID:** `OPP-2026-12-10-28771`
- **Domain:** `Machine Learning / AI (cs.LG; cs.AI)`
- **Python Verifier (`-W error`):** [`verify_snbridge_offpolicy_llm.py`](./verify_snbridge_offpolicy_llm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c0e70e61471a2409ae598e20e769837126b97335113909d2becfdf7c3cc645c5`
- **Lean 4.36.0 Module:** [`SnbridgeOffpolicyLlm.lean`](./SnbridgeOffpolicyLlm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies self-normalized off-policy logit weights alpha = [1/2, 1/4, 1/4] with exact log-Z cancellation (eq:alpha, prop:double-cancel), zero-sum centered logit step with exact L1 norm bound 9/2 = (M+1)^2/(2M)|A| (prop:bounded, eq:l1-bound), and master equation baseline invariance (thm:master).

- Verified 3 exact-Q off-policy LLM RL suites confirming Z-invariant joint self-normalization, zero-sum L1 step tightness 9/2, and normalized bridge baselines
- Formalized 20 Init-only Lean 4.36.0 theorems including four_alpha_one_sub_alpha_le_one, logit_update_zero_sum, and softmax_shift_invariant_diff (ALL_ZERO_BAD)
