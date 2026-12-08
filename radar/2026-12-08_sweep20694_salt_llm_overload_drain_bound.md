# Sweep #20694 — SALT: Fail-Fast Session Admission for Prefix-Cached LLM Serving under Overload (`arXiv:2612.11196`, Cycle #2242)

- **Date:** 2026-12-08
- **Paper:** *SALT: Fail-Fast Session Admission for Prefix-Cached LLM Serving under Overload*, `arXiv:2612.11196` (`Fail-Fast LLM Serving & Queueing Theory (cs.DC, cs.LG, cs.PF)`)
- **Contribution:** [#18908 — `contributions/2026-12-08_salt_llm_overload_drain_bound/NOTE.md`](../contributions/2026-12-08_salt_llm_overload_drain_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20724` | **Verifier SHA-256:** `3102cc7cb85c0ecba673fd43b6ca90631b4cba961e02691bea198ff200ffb9e3`
- **Verification:** **CLEAN PASS** — `python -W error verify_salt_llm_overload_drain_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SaltLlmOverloadDrainBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q prefix-cached LLM overload configurations confirming drain-time conservation and TTL window charge clamping
- Formalized 20 Init-only Lean 4.36.0 theorems including overloadBacklog_anti_tau, ttlCharge_shift, and ttlCharge_mono_z (ALL_ZERO_BAD)
