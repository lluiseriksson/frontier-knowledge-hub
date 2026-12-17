# formal-papers-2026: A Note on the Complexity of Directed Clique (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gutowski-Rams), [github:google-deepmind/formal-papers-2026/2602.11773](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11773)
- **Date (UTC):** 2026-12-17T21:55:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d6b8e86a063a40d`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_directed_clique_complex.py`](src/verify_gdm_directed_clique_complex.py), [`lean/GdmDirectedCliqueComplex.lean`](lean/GdmDirectedCliqueComplex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.11773](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11773)) formalizes Gutowski and Rams's note on the complexity of directed clique in Lean 4.

## Our Verified Contribution

1. **Universal Digraph-Clique Reduction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Directed Clique Complexity Audit (Python `0/0/0`, `2d6b8e86a063a40d`):** exact rational/integer audit.
