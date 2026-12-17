# formal-papers-2026: Block Encoding of Sparse Periodic-Diagonal Matrices (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Zecchi-Sanavio-Cappelli-Perotto), [github:google-deepmind/formal-papers-2026/2602.10589](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10589)
- **Date (UTC):** 2026-12-17T12:46:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`adda6e818869d513`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_sparse_periodic_block_enc.py`](src/verify_gdm_sparse_periodic_block_enc.py), [`lean/GdmSparsePeriodicBlockEnc.lean`](lean/GdmSparsePeriodicBlockEnc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10589](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10589)) formalizes Zecchi, Sanavio, Cappelli, and Perotto's block encoding of sparse matrices with a periodic diagonal structure in Lean 4.

## Our Verified Contribution

1. **Universal Periodic-Diagonal Unitary-Encoding Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Periodic-Diagonal Block Encoding Audit (Python `0/0/0`, `adda6e818869d513`):** exact rational/integer audit.
