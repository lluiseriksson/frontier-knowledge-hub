# formal-papers-2026: Rank- & Determinant-Preserving Maps of Matrix Algebras (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Oksana Bezushchak), [github:google-deepmind/formal-papers-2026/2601.06950](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06950)
- **Date (UTC):** 2026-12-09T04:10:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fabf697c84781bfa`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_matrix_alg_rank_det.py`](src/verify_gdm_matrix_alg_rank_det.py), [`lean/GdmMatrixAlgRankDet.lean`](lean/GdmMatrixAlgRankDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06950](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06950)) formalizes Oksana Bezushchak's normalized rank- and determinant-preserving maps on locally matrix algebras in Lean 4.

## Our Verified Contribution

1. **Universal Rank-Nullity Homomorphism Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Matrix Algebra Rank-Det Audit (Python `0/0/0`, `fabf697c84781bfa`):** exact-Q/integer verification.
