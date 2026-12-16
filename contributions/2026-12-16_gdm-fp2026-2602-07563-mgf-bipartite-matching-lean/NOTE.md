# formal-papers-2026: Moment Generating Functions for Bipartite Matching (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wastlund), [github:google-deepmind/formal-papers-2026/2602.07563](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07563)
- **Date (UTC):** 2026-12-16T14:21:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`917598825770873d`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_mgf_bipartite_matching.py`](src/verify_gdm_mgf_bipartite_matching.py), [`lean/GdmMgfBipartiteMatching.lean`](lean/GdmMgfBipartiteMatching.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07563](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07563)) formalizes Wastlund's moment generating functions in combinatorial optimization for bipartite matching in Lean 4.

## Our Verified Contribution

1. **Universal Replica-Symmetry Matching Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Bipartite Matching MGF Audit (Python `0/0/0`, `917598825770873d`):** exact rational/integer audit.
