# Sweep #3985 — AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection: Constructive Lean 4 Universal block-aligned KV reduction proving selecting `bKeep < bAll` blocks of non-empty size `1 <= blk` strictly reduces KV-cache token storage (`bKeep * blk < bAll * blk`) (`arXiv:2612.01782`)

- **Date (UTC):** 2026-12-04T09:44:49Z
- **Original author(s):** Shanchen Pang, Junyi Li, Chenhao Zhang, Xiaojian Liao, Meng Han ([arXiv:2612.01782](https://arxiv.org/abs/2612.01782))
- **Contribution:** `contributions/2026-12-04_alignkv-block-sel-lean` (#3885)
- **Verification:** Python `0/0/0` (`88e6cb489755ffda`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal block-aligned KV reduction proving selecting `bKeep < bAll` blocks of non-empty size `1 <= blk` strictly reduces KV-cache token storage (`bKeep * blk < bAll * blk`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AlignKV Block-Aligned KV-Cache Selection Savings) (`0/0/0`):** exact arithmetic audit (`88e6cb489755ffda`).
