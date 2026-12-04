# KV-SLAM: Real-Time SLAM via Flexible KV Caching: Constructive Lean 4 Universal Flexible KV-Cache Eviction Bound proving positive evicted tokens `nEvict >= 1` with `nCache + nEvict = nFull` guarantees `nCache < nFull`

- **Original Paper:** Shuyuan Zhang, Yuzhou Cheng, Marwan Taher, Andrew J. Davison, [arXiv:2612.00050](https://arxiv.org/abs/2612.00050)
- **Date (UTC):** 2026-12-04T12:06:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff259a00a8ae0eed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kv_slam_cache.py`](src/verify_kv_slam_cache.py), [`lean/KvSlamCache.lean`](lean/KvSlamCache.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuyuan Zhang, Yuzhou Cheng, Marwan Taher, Andrew J. Davison ([arXiv:2612.00050](https://arxiv.org/abs/2612.00050), *KV-SLAM: Real-Time SLAM via Flexible KV Caching*) study KV-SLAM: Real-Time SLAM via Flexible KV Caching.

## Our Verified Contribution

1. **Universal Flexible KV-Cache Eviction Bound proving positive evicted tokens `nEvict >= 1` with `nCache + nEvict = nFull` guarantees `nCache < nFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KV-SLAM Flexible Keyframe KV-Cache Memory Savings Bound) (Python `0/0/0`, `ff259a00a8ae0eed`):** exact-Q/integer verification.
