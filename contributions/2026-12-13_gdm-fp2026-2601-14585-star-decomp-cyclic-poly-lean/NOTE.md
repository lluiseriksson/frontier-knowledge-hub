# formal-papers-2026: Star Decompositions of a Cyclic Polygon (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Tomoki Nakamigawa), [github:google-deepmind/formal-papers-2026/2601.14585](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.14585)
- **Date (UTC):** 2026-12-13T04:06:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`799d7ded91e64804`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_star_decomp_cyclic_poly.py`](src/verify_gdm_star_decomp_cyclic_poly.py), [`lean/GdmStarDecompCyclicPoly.lean`](lean/GdmStarDecompCyclicPoly.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.14585](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.14585)) formalizes Tomoki Nakamigawa's star decomposition theorems for cyclic polygons in Lean 4.

## Our Verified Contribution

1. **Universal Chord-Crossing Flip-Graph Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Cyclic Polygon Star Decomposition Audit (Python `0/0/0`, `799d7ded91e64804`):** exact rational/integer audit.
