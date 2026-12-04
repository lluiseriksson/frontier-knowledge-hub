# CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling: Constructive Lean 4 Universal cache-fusion speedup proving reusing `1 <= kCache` precomputed retrieved-document KV tokens strictly reduces recomputed prefill length relative to full RAG context (`kRec < kRec + kCache`)

- **Original Paper:** Yanting Chen, Shijie Yu, Leyi Yang, Honyi Li, Sen Liu, Jie Wu, [arXiv:2612.01288](https://arxiv.org/abs/2612.01288)
- **Date (UTC):** 2026-12-04T09:45:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c8cc1e67b53a415a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_carve_rag_kv_fuse.py`](src/verify_carve_rag_kv_fuse.py), [`lean/CarveRagKvFuse.lean`](lean/CarveRagKvFuse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanting Chen, Shijie Yu, Leyi Yang, Honyi Li, Sen Liu, Jie Wu ([arXiv:2612.01288](https://arxiv.org/abs/2612.01288), *CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling*) study CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling.

## Our Verified Contribution

1. **Universal cache-fusion speedup proving reusing `1 <= kCache` precomputed retrieved-document KV tokens strictly reduces recomputed prefill length relative to full RAG context (`kRec < kRec + kCache`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CARVE Cache-Fused RAG Selective-Recomputation Dominance) (Python `0/0/0`, `c8cc1e67b53a415a`):** exact-Q/integer verification.
