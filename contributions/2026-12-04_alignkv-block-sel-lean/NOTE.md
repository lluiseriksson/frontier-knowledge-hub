# AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection: Constructive Lean 4 Universal block-aligned KV reduction proving selecting `bKeep < bAll` blocks of non-empty size `1 <= blk` strictly reduces KV-cache token storage (`bKeep * blk < bAll * blk`)

- **Original Paper:** Shanchen Pang, Junyi Li, Chenhao Zhang, Xiaojian Liao, Meng Han, [arXiv:2612.01782](https://arxiv.org/abs/2612.01782)
- **Date (UTC):** 2026-12-04T09:44:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`88e6cb489755ffda`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alignkv_block_sel.py`](src/verify_alignkv_block_sel.py), [`lean/AlignkvBlockSel.lean`](lean/AlignkvBlockSel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shanchen Pang, Junyi Li, Chenhao Zhang, Xiaojian Liao, Meng Han ([arXiv:2612.01782](https://arxiv.org/abs/2612.01782), *AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection*) study AlignKV: Exact Evidence Recovery via Future-Use Distillation and Block-Aligned KV Selection.

## Our Verified Contribution

1. **Universal block-aligned KV reduction proving selecting `bKeep < bAll` blocks of non-empty size `1 <= blk` strictly reduces KV-cache token storage (`bKeep * blk < bAll * blk`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AlignKV Block-Aligned KV-Cache Selection Savings) (Python `0/0/0`, `88e6cb489755ffda`):** exact-Q/integer verification.
