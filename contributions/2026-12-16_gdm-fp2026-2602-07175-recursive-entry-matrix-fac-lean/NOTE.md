# formal-papers-2026: Factorizations of Matrices with Recursive Entries (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chen-Moghaddamfar-Moghaddamfar), [github:google-deepmind/formal-papers-2026/2602.07175](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07175)
- **Date (UTC):** 2026-12-16T11:53:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0d170c2e72c6bea1`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_recursive_entry_matrix_fac.py`](src/verify_gdm_recursive_entry_matrix_fac.py), [`lean/GdmRecursiveEntryMatrixFac.lean`](lean/GdmRecursiveEntryMatrixFac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07175](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07175)) formalizes Chen and Moghaddamfar's factorizations of matrices with recursive entries in Lean 4.

## Our Verified Contribution

1. **Universal Riordan-LU Factorization Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Recursive Matrix Factorization Audit (Python `0/0/0`, `0d170c2e72c6bea1`):** exact rational/integer audit.
