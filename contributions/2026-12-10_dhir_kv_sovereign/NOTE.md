# Dhir: Sovereign Compact Foundation Models Pretrained from Scratch on TPUs (`arXiv:2612.09052`)

- **Cycle:** `#3095` | **Contrib:** `#24985` | **Sweep:** `#27776`
- **Opportunity ID:** `OPP-2026-12-10-27681`
- **Domain:** `Computation and Language / AI (cs.CL; cs.AI)`
- **Python Verifier (`-W error`):** [`verify_dhir_kv_sovereign.py`](./verify_dhir_kv_sovereign.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d5b6b17a79885c61aedebaec90db607cc1e3c7077d7d1f3c1eb7f7d01a22cef2`
- **Lean 4.36.0 Module:** [`DhirKvSovereign.lean`](./DhirKvSovereign.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies KV cache per-token scaling eq:kv-per-token, exact domain-weight mixture inversion eq:data:weights, and clipped RLVR reward bounds eq:reward.

- Verified 3 exact-Q architecture & mixture suites confirming byte-exact GQA KV scaling, exact round-trip unnormalized-to-token weight bijection, and verifier reward bounds [0, 11/10]
- Formalized 20 Init-only Lean 4.36.0 theorems including kv_cache_monotone_layers, reward_cap_le_upper, and rms_sq_sum_nonneg (ALL_ZERO_BAD)
