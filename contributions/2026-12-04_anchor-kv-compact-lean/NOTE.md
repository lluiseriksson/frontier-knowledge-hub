# Anchor: Amortized KV-Cache Compaction for Procedural Skills: Constructive Lean 4 Universal KV-cache memory reduction proving compacting per-layer cached tokens (`kCmp < kRaw`) strictly lowers total KV memory across `1 <= L` transformer layers (`L * kCmp < L * kRaw`)

- **Original Paper:** Weixing Wang, Kexin Wang, Benjamin Bergner, Shayan Jawed, Yinghan Zhao, Bei Chen, [arXiv:2612.02283](https://arxiv.org/abs/2612.02283)
- **Date (UTC):** 2026-12-04T09:44:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c275d13464e0b046`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_anchor_kv_compact.py`](src/verify_anchor_kv_compact.py), [`lean/AnchorKvCompact.lean`](lean/AnchorKvCompact.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weixing Wang, Kexin Wang, Benjamin Bergner, Shayan Jawed, Yinghan Zhao, Bei Chen ([arXiv:2612.02283](https://arxiv.org/abs/2612.02283), *Anchor: Amortized KV-Cache Compaction for Procedural Skills*) study Anchor: Amortized KV-Cache Compaction for Procedural Skills.

## Our Verified Contribution

1. **Universal KV-cache memory reduction proving compacting per-layer cached tokens (`kCmp < kRaw`) strictly lowers total KV memory across `1 <= L` transformer layers (`L * kCmp < L * kRaw`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anchor Amortized Procedural-Skill KV-Cache Compaction Memory Dominance) (Python `0/0/0`, `c275d13464e0b046`):** exact-Q/integer verification.
