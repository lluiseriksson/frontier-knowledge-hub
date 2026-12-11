# formal-papers-2026: Safeguarded Quasi-Newton Penalty Decomposition over Sparse Symmetric Sets (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mousavi-Kimiaei et al.), [github:google-deepmind/formal-papers-2026/2601.12383](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12383)
- **Date (UTC):** 2026-12-11T09:38:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9932b90428747633`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_qn_sparse_sym_decomp.py`](src/verify_gdm_qn_sparse_sym_decomp.py), [`lean/GdmQnSparseSymDecomp.lean`](lean/GdmQnSparseSymDecomp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12383](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12383)) formalizes Mousavi, Kimiaei et al.'s safeguarded quasi-Newton penalty decomposition for minimization over sparse symmetric sets in Lean 4.

## Our Verified Contribution

1. **Universal Penalty-Splitting Subspace Descent Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Sparse Symmetric Quasi-Newton Audit (Python `0/0/0`, `9932b90428747633`):** exact rational/integer audit.
