# formal-papers-2026: Generalized Inverses of Matrix Products (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Karpowicz-Strang), [github:google-deepmind/formal-papers-2026/2602.00386](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00386)
- **Date (UTC):** 2026-12-14T20:18:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6cb76edb41e9b9f0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gen_inverses_matrix_prod.py`](src/verify_gdm_gen_inverses_matrix_prod.py), [`lean/GdmGenInversesMatrixProd.lean`](lean/GdmGenInversesMatrixProd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.00386](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00386)) formalizes Karpowicz and Strang's generalized inverses of matrix products from fundamental subspaces to randomized decompositions in Lean 4.

## Our Verified Contribution

1. **Universal Moore-Penrose Subspace-Product Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Generalized Inverses Matrix Products Audit (Python `0/0/0`, `6cb76edb41e9b9f0`):** exact rational/integer audit.
