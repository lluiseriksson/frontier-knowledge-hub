# Rewind-HNSW: Memory-Efficient Rewindable HNSW: Constructive Lean 4 Universal temporal-snapshot visibility theorem (`tins ≤ tr1 < tr2 < tfut`)

- **Original Paper:** Victor Harry Shea, Qi Chen, Baotong Lu, Qianxi Zhang, Tianzheng Wang, Kaisong Huang, [arXiv:2612.03064](https://arxiv.org/abs/2612.03064)
- **Date (UTC):** 2026-12-04T02:33:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fd4a9c8f9e5df848`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rewind_hnsw_ts.py`](src/verify_rewind_hnsw_ts.py), [`lean/RewindHnswTs.lean`](lean/RewindHnswTs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Victor Harry Shea, Qi Chen, Baotong Lu, Qianxi Zhang, Tianzheng Wang, Kaisong Huang ([arXiv:2612.03064](https://arxiv.org/abs/2612.03064), *Rewind-HNSW: Memory-Efficient Rewindable HNSW*) study Rewind-HNSW: Memory-Efficient Rewindable HNSW.

## Our Verified Contribution

1. **Universal temporal-snapshot visibility theorem (`tins ≤ tr1 < tr2 < tfut`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`Rewind-HNSW` Memory-Efficient Temporal Vector Index: Snapshot Monotonicity) (Python `0/0/0`, `fd4a9c8f9e5df848`):** exact-Q/integer verification.
