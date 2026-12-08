# What Learned KV-Cache Compensation Actually Repairs (`arXiv:2612.11620`)

- **Cycle:** `#2073` | **Contrib:** `#18739` | **Sweep:** `#20525`
- **Opportunity ID:** `OPP-2026-12-08-20555`
- **Domain:** `LLM KV-Cache Compression & Attention Repair (cs.LG, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_kv_cache_convex_partition_absorption.py`](./verify_kv_cache_convex_partition_absorption.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=4c051e3b4fae74f520850bd5f741ea90fcc5c3cbf5bf33e01828947aec407ceb`
- **Lean 4.36.0 Module:** [`lean/KvCacheConvexPartitionAbsorption.lean`](./lean/KvCacheConvexPartitionAbsorption.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies kept/evicted partition convex mixture o_full = lam o_X + (1-lam) o_E and exact residual absorption identity o_hat(o_E^*) == o_full.

- Verified 4 exact-Q kept/evicted softmax partition mixtures and exact mis-calibration absorption repairs
- Formalized 20 Init-only Lean 4.36.0 theorems including absorbNum_exact_repair_identity, attnMixNum_lower_bound, and attnMixNum_upper_bound (ALL_ZERO_BAD)
