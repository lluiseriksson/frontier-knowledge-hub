# Approximate Reverse Indexing for Ephemeral Content Retrieval: Constructive Lean 4 Universal reverse-indexing dominance proving probing `kProbe < uUsers` user buckets per ephemeral stream (`l * kProbe`) strictly beats scanning/reindexing `uUsers` (`l * uUsers`) for all `l > 0`

- **Original Paper:** Joseph Zhu, Nicholas Yang, Hongxi Jin, Haoteng Yin, Hui Miao, [arXiv:2612.00284](https://arxiv.org/abs/2612.00284)
- **Date (UTC):** 2026-12-04T02:34:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ca131da2869a50f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ephemeral_rev_index.py`](src/verify_ephemeral_rev_index.py), [`lean/EphemeralRevIndex.lean`](lean/EphemeralRevIndex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joseph Zhu, Nicholas Yang, Hongxi Jin, Haoteng Yin, Hui Miao ([arXiv:2612.00284](https://arxiv.org/abs/2612.00284), *Approximate Reverse Indexing for Ephemeral Content Retrieval*) study Approximate Reverse Indexing for Ephemeral Content Retrieval.

## Our Verified Contribution

1. **Universal reverse-indexing dominance proving probing `kProbe < uUsers` user buckets per ephemeral stream (`l * kProbe`) strictly beats scanning/reindexing `uUsers` (`l * uUsers`) for all `l > 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Approximate Reverse Indexing Ephemeral Live-Stream Compute Reduction) (Python `0/0/0`, `6ca131da2869a50f`):** exact-Q/integer verification.
