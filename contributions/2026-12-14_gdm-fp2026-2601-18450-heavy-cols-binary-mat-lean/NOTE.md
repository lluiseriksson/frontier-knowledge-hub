# formal-papers-2026: Heavy Columns in Binary Matrices with Distinct Rows (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Jamolidin K. Abdurakhmanov), [github:google-deepmind/formal-papers-2026/2601.18450](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18450)
- **Date (UTC):** 2026-12-14T01:29:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c261daf0082e4ca`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_heavy_cols_binary_mat.py`](src/verify_gdm_heavy_cols_binary_mat.py), [`lean/GdmHeavyColsBinaryMat.lean`](lean/GdmHeavyColsBinaryMat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.18450](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18450)) formalizes Jamolidin K. Abdurakhmanov's existence of heavy columns in binary matrices with distinct rows in Lean 4.

## Our Verified Contribution

1. **Universal Distinct-Row Column-Weight Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Heavy-Column Binary Matrix Audit (Python `0/0/0`, `7c261daf0082e4ca`):** exact rational/integer audit.
