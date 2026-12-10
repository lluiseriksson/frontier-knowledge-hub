# Sweep #27776 — Dhir: Sovereign Compact Foundation Models Pretrained from Scratch on TPUs (`arXiv:2612.09052`, Cycle #3095)

- **Date:** 2026-12-10
- **Paper:** *Dhir: Sovereign Compact Foundation Models Pretrained from Scratch on TPUs*, `arXiv:2612.09052` (`Computation and Language / AI (cs.CL; cs.AI)`)
- **Contribution:** [#24985 — `contributions/2026-12-10_dhir_kv_sovereign/NOTE.md`](../contributions/2026-12-10_dhir_kv_sovereign/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27681` | **Verifier SHA-256:** `d5b6b17a79885c61aedebaec90db607cc1e3c7077d7d1f3c1eb7f7d01a22cef2`
- **Verification:** **CLEAN PASS** — `python -W error verify_dhir_kv_sovereign.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DhirKvSovereign.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q architecture & mixture suites confirming byte-exact GQA KV scaling, exact round-trip unnormalized-to-token weight bijection, and verifier reward bounds [0, 11/10]
- Formalized 20 Init-only Lean 4.36.0 theorems including kv_cache_monotone_layers, reward_cap_le_upper, and rms_sq_sum_nonneg (ALL_ZERO_BAD)
