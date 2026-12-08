# Sweep #20525 — What Learned KV-Cache Compensation Actually Repairs (`arXiv:2612.11620`, Cycle #2073)

- **Date:** 2026-12-08
- **Paper:** *What Learned KV-Cache Compensation Actually Repairs*, `arXiv:2612.11620` (`LLM KV-Cache Compression & Attention Repair (cs.LG, cs.CL)`)
- **Contribution:** [#18739 — `contributions/2026-12-08_kv_cache_convex_partition_absorption/NOTE.md`](../contributions/2026-12-08_kv_cache_convex_partition_absorption/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20555` | **Verifier SHA-256:** `4c051e3b4fae74f520850bd5f741ea90fcc5c3cbf5bf33e01828947aec407ceb`
- **Verification:** **CLEAN PASS** — `python -W error verify_kv_cache_convex_partition_absorption.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KvCacheConvexPartitionAbsorption.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q kept/evicted softmax partition mixtures and exact mis-calibration absorption repairs
- Formalized 20 Init-only Lean 4.36.0 theorems including absorbNum_exact_repair_identity, attnMixNum_lower_bound, and attnMixNum_upper_bound (ALL_ZERO_BAD)
