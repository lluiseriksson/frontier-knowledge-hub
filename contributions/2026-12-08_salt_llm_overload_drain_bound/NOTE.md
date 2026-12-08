# SALT: Fail-Fast Session Admission for Prefix-Cached LLM Serving under Overload (`arXiv:2612.11196`)

- **Cycle:** `#2242` | **Contrib:** `#18908` | **Sweep:** `#20694`
- **Opportunity ID:** `OPP-2026-12-08-20724`
- **Domain:** `Fail-Fast LLM Serving & Queueing Theory (cs.DC, cs.LG, cs.PF)`
- **Python Verifier (`-W error`):** [`verify_salt_llm_overload_drain_bound.py`](./verify_salt_llm_overload_drain_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3102cc7cb85c0ecba673fd43b6ca90631b4cba961e02691bea198ff200ffb9e3`
- **Lean 4.36.0 Module:** [`lean/SaltLlmOverloadDrainBound.lean`](./lean/SaltLlmOverloadDrainBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SALT overload drain rate conservation W*mu*(1-rho_W) = W*mu - lam_lo, linear backlog monotonicity, and TTL idle budget min(z, h).

- Verified 3 exact-Q prefix-cached LLM overload configurations confirming drain-time conservation and TTL window charge clamping
- Formalized 20 Init-only Lean 4.36.0 theorems including overloadBacklog_anti_tau, ttlCharge_shift, and ttlCharge_mono_z (ALL_ZERO_BAD)
