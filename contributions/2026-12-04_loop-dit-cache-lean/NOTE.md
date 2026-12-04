# Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers: Constructive Lean 4 Universal training-free caching speedup bound proving reusing at least one cached loop iteration (`1 <= sCache`) inside `sComp + sCache = sTot` strictly lowers evaluated DiT blocks (`sComp < sTot`)

- **Original Paper:** Shangye Song, Yun Sing Koh, Xinyu Zhang, [arXiv:2612.02451](https://arxiv.org/abs/2612.02451)
- **Date (UTC):** 2026-12-04T09:44:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6bc61cb5ba0ef8b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loop_dit_cache.py`](src/verify_loop_dit_cache.py), [`lean/LoopDitCache.lean`](lean/LoopDitCache.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shangye Song, Yun Sing Koh, Xinyu Zhang ([arXiv:2612.02451](https://arxiv.org/abs/2612.02451), *Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers*) study Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers.

## Our Verified Contribution

1. **Universal training-free caching speedup bound proving reusing at least one cached loop iteration (`1 <= sCache`) inside `sComp + sCache = sTot` strictly lowers evaluated DiT blocks (`sComp < sTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Loop-Guided Looped-DiT Caching Compute-Reduction Partition Law) (Python `0/0/0`, `6bc61cb5ba0ef8b1`):** exact-Q/integer verification.
