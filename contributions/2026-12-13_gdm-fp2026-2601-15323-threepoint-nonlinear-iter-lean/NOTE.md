# formal-papers-2026: Iterative Three-Point Method for Nonlinear Systems (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Cadenas-Mendoza), [github:google-deepmind/formal-papers-2026/2601.15323](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15323)
- **Date (UTC):** 2026-12-13T08:07:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc4ba9b360418bc8`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_threepoint_nonlinear_iter.py`](src/verify_gdm_threepoint_nonlinear_iter.py), [`lean/GdmThreepointNonlinearIter.lean`](lean/GdmThreepointNonlinearIter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15323](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15323)) formalizes Cadenas and Mendoza's iterative three-point nonlinear solver in Lean 4.

## Our Verified Contribution

1. **Universal High-Order Contraction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Three-Point Nonlinear Solver Audit (Python `0/0/0`, `cc4ba9b360418bc8`):** exact rational/integer audit.
