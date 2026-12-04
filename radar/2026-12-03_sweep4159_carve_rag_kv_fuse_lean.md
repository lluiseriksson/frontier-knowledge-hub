# Sweep #4159 — CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling: Constructive Lean 4 Universal cache-fusion speedup proving reusing `1 <= kCache` precomputed retrieved-document KV tokens strictly reduces recomputed prefill length relative to full RAG context (`kRec < kRec + kCache`) (`arXiv:2612.01288`)

- **Date (UTC):** 2026-12-04T09:45:27Z
- **Original author(s):** Yanting Chen, Shijie Yu, Leyi Yang, Honyi Li, Sen Liu, Jie Wu ([arXiv:2612.01288](https://arxiv.org/abs/2612.01288))
- **Contribution:** `contributions/2026-12-04_carve-rag-kv-fuse-lean` (#4059)
- **Verification:** Python `0/0/0` (`c8cc1e67b53a415a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal cache-fusion speedup proving reusing `1 <= kCache` precomputed retrieved-document KV tokens strictly reduces recomputed prefill length relative to full RAG context (`kRec < kRec + kCache`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CARVE Cache-Fused RAG Selective-Recomputation Dominance) (`0/0/0`):** exact arithmetic audit (`c8cc1e67b53a415a`).
