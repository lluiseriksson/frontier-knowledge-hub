# Asynchronous Pipeline PoW Consensus Scaling (iacr:2026/141, Kim): Constructive Lean 4.36.0 Throughput Split

- **Original Source:** Gyu Chol Kim, [iacr:2026/141](https://eprint.iacr.org/2026/141)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0f2519869a73a36`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_async_pow_pipeline.py`](src/verify_async_pow_pipeline.py), [`lean/AsyncPowPipeline.lean`](lean/AsyncPowPipeline.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Gyu Chol Kim ([iacr:2026/141](https://eprint.iacr.org/2026/141), *Minimizing Mempool Dependency in PoW Mining on Blockchain*) decouples mempool dependency via asynchronous consensus pipelines.

## Our Verified Contribution

1. **Universal Block-Epoch Pipeline Bandwidth Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Asynchronous PoW Throughput Audit (Python `0/0/0`, `d0f2519869a73a36`):** exact-Q/integer verification.
