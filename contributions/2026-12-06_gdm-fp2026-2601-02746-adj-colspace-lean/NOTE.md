# formal-papers-2026: Column Space of the Adjacency Matrix Conjecture (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Akansha-Sivakumar), [github:google-deepmind/formal-papers-2026/2601.02746](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02746)
- **Date (UTC):** 2026-12-07T08:20:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e1dd026a5194f17`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_adj_colspace_conj.py`](src/verify_gdm_adj_colspace_conj.py), [`lean/GdmAdjColspaceConj.lean`](lean/GdmAdjColspaceConj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02746](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02746)) formalizes S. Akansha and K. C. Sivakumar's affirmative results on the adjacency matrix column-space conjecture in Lean 4.

## Our Verified Contribution

1. **Universal Rank-Nullity Adjacency Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Adjacency Column-Space Audit (Python `0/0/0`, `1e1dd026a5194f17`):** exact-Q/integer verification.
