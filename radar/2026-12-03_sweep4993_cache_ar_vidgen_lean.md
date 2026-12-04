# Sweep #4993 — What to Cache for Consistent Autoregressive Video Generation: Constructive Lean 4 Universal Selective-Video-Cache Capacity Bound proving anchor-frame slots `kAnc` plus rolling-recent slots `kRec` inside budget `kAnc + kRec <= kCap` guarantee bounded memory `kAnc <= kCap ∧ kRec <= kCap - kAnc` (`arXiv:2612.04959`)

- **Date (UTC):** 2026-12-04T18:59:49Z
- **Original author(s):** Yishan Huang, Xiaoxi Liang, Haonan An, Jiasheng Zhang, Renlong Chen ([arXiv:2612.04959](https://arxiv.org/abs/2612.04959))
- **Contribution:** `contributions/2026-12-04_cache-ar-vidgen-lean` (#4847)
- **Verification:** Python `0/0/0` (`865b1f04046d852f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Selective-Video-Cache Capacity Bound proving anchor-frame slots `kAnc` plus rolling-recent slots `kRec` inside budget `kAnc + kRec <= kCap` guarantee bounded memory `kAnc <= kCap ∧ kRec <= kCap - kAnc` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Autoregressive Video Generation Selective Anchor-Plus-Recent KV-Cache Bound) (`0/0/0`):** exact arithmetic audit (`865b1f04046d852f`).
