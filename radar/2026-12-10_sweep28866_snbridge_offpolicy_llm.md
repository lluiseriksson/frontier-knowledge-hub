# Sweep #28866 — SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization (`arXiv:2612.08480`, Cycle #3295)

- **Date:** 2026-12-10
- **Paper:** *SN-Bridge: Stabilizing Off-Policy LLM Reinforcement Learning via Joint Self-Normalization*, `arXiv:2612.08480` (`Machine Learning / AI (cs.LG; cs.AI)`)
- **Contribution:** [#25880 — `contributions/2026-12-10_snbridge_offpolicy_llm/NOTE.md`](../contributions/2026-12-10_snbridge_offpolicy_llm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28771` | **Verifier SHA-256:** `c0e70e61471a2409ae598e20e769837126b97335113909d2becfdf7c3cc645c5`
- **Verification:** **CLEAN PASS** — `python -W error verify_snbridge_offpolicy_llm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SnbridgeOffpolicyLlm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q off-policy LLM RL suites confirming Z-invariant joint self-normalization, zero-sum L1 step tightness 9/2, and normalized bridge baselines
- Formalized 20 Init-only Lean 4.36.0 theorems including four_alpha_one_sub_alpha_le_one, logit_update_zero_sum, and softmax_shift_invariant_diff (ALL_ZERO_BAD)
