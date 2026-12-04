# Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression: Constructive Lean 4 Universal Non-Uniform KV Cache Compression Bound proving combined near-plus-far compressed keys `kNear + kFar < kFull` strictly dominate both individual cache budgets

- **Original Paper:** Yaosheng Fu, [arXiv:2612.00550](https://arxiv.org/abs/2612.00550)
- **Date (UTC):** 2026-12-04T12:05:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`274ce57a2dedb57d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nca_kv_compress.py`](src/verify_nca_kv_compress.py), [`lean/NcaKvCompress.lean`](lean/NcaKvCompress.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yaosheng Fu ([arXiv:2612.00550](https://arxiv.org/abs/2612.00550), *Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression*) study Native Compressed Attention: Trainable Attention with Non-Uniform KV Compression.

## Our Verified Contribution

1. **Universal Non-Uniform KV Cache Compression Bound proving combined near-plus-far compressed keys `kNear + kFar < kFull` strictly dominate both individual cache budgets (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Native Compressed Attention Non-Uniform KV Cache Savings) (Python `0/0/0`, `274ce57a2dedb57d`):** exact-Q/integer verification.
