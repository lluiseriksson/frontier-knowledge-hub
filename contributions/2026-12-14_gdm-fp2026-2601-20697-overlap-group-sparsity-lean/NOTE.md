# formal-papers-2026: Adaptive Dimension Reduction for Overlapping Group Sparsity (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bai-Poon-Liang), [github:google-deepmind/formal-papers-2026/2601.20697](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20697)
- **Date (UTC):** 2026-12-14T10:30:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98635de391218480`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_overlap_group_sparsity.py`](src/verify_gdm_overlap_group_sparsity.py), [`lean/GdmOverlapGroupSparsity.lean`](lean/GdmOverlapGroupSparsity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20697](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20697)) formalizes Bai, Poon, and Liang's adaptive dimension reduction for overlapping group sparsity in Lean 4.

## Our Verified Contribution

1. **Universal Safe-Screening Group-Support Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Overlapping Group Sparsity Audit (Python `0/0/0`, `98635de391218480`):** exact rational/integer audit.
