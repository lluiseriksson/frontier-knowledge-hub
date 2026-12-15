# formal-papers-2026: Connectedness of Unions of Random Graphs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bloznelis), [github:google-deepmind/formal-papers-2026/2602.02166](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02166)
- **Date (UTC):** 2026-12-15T04:35:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a45e248cf24896ad`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_random_graph_union_conn.py`](src/verify_gdm_random_graph_union_conn.py), [`lean/GdmRandomGraphUnionConn.lean`](lean/GdmRandomGraphUnionConn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.02166](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02166)) formalizes Bloznelis's strength of connectedness of unions of random graphs in Lean 4.

## Our Verified Contribution

1. **Universal Random-Union Edge-Connectivity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Random Graph Union Connectivity Audit (Python `0/0/0`, `a45e248cf24896ad`):** exact rational/integer audit.
