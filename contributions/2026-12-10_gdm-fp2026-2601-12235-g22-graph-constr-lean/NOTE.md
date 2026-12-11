# formal-papers-2026: An alternative construction of the G_2(2)-graph (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Koichi Inoue), [github:google-deepmind/formal-papers-2026/2601.12235](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12235)
- **Date (UTC):** 2026-12-11T07:17:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5aa76ffba656a09d`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_g22_graph_constr.py`](src/verify_gdm_g22_graph_constr.py), [`lean/GdmG22GraphConstr.lean`](lean/GdmG22GraphConstr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12235](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12235)) formalizes Koichi Inoue's alternative algebraic construction of the strongly regular G_2(2)-graph in Lean 4.

## Our Verified Contribution

1. **Universal Strongly-Regular Cayley Eigenvalue Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q G_2(2)-Graph Construction Audit (Python `0/0/0`, `5aa76ffba656a09d`):** exact rational/integer audit.
