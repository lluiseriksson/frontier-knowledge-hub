# formal-papers-2026: Restoring Similarity in Randomized Krylov Methods (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Grigori-Kressner-Shao-Simunec), [github:google-deepmind/formal-papers-2026/2601.10248](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10248)
- **Date (UTC):** 2026-12-10T06:55:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3aafae908c4776c9`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_rand_krylov_similarity.py`](src/verify_gdm_rand_krylov_similarity.py), [`lean/GdmRandKrylovSimilarity.lean`](lean/GdmRandKrylovSimilarity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10248](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10248)) formalizes Grigori, Kressner, Shao, and Simunec's similarity restoration in randomized Krylov methods in Lean 4.

## Our Verified Contribution

1. **Universal Oblique-Subspace Eigenvalue Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Randomized Krylov Audit (Python `0/0/0`, `3aafae908c4776c9`):** exact rational/integer audit.
