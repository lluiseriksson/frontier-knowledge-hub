# Cycle #2073 — KV-Cache Partition-Function Convex Decomposition & Residual Absorption (`arXiv:2612.11620`)

- **Paper:** Satyam Rai, *What Learned KV-Cache Compensation Actually Repairs*, [`arXiv:2612.11620`](https://arxiv.org/abs/2612.11620) (`cs.LG`, `cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_kv_cache_convex_partition_absorption.py`](./verify_kv_cache_convex_partition_absorption.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/KvCacheConvexPartitionAbsorption.lean`](./lean/KvCacheConvexPartitionAbsorption.lean)

## Verified Core Results
1. **Exact Attention Output Convex Mixture (`appendix.tex`):** Exact check that splitting keys into kept (`K`) and evicted (`E`) partition sums `(Z_X, Z_E)` yields `o_full = lambda o_X + (1 - lambda) o_E` with `lambda = Z_X / (Z_X + Z_E) in [0, 1]`.
2. **Residual Absorption Exact Repair (`eq:absorb`):** Exact algebraic identity proving `o_hat(o_E^*) == o_full` whenever `o_E^* = o_E + ((lambda - lambda_hat)/(1 - lambda_hat))(o_X - o_E)` for any mis-calibrated weight `lambda_hat < 1`.
