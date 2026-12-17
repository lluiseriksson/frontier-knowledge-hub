# formal-papers-2026: L'Hopital Rules for Complex-Valued Functions in Higher Dimensions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chern-Ishida), [github:google-deepmind/formal-papers-2026/2602.09958](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09958)
- **Date (UTC):** 2026-12-17T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e5b8dc9a10b85c7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_lhopital_complex_highdim.py`](src/verify_gdm_lhopital_complex_highdim.py), [`lean/GdmLhopitalComplexHighdim.lean`](lean/GdmLhopitalComplexHighdim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.09958](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09958)) formalizes Chern and Ishida's L'Hopital rules for complex-valued functions in higher dimensions in Lean 4.

## Our Verified Contribution

1. **Universal Multidimensional Complex-Ratio Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Complex L'Hopital High-Dim Audit (Python `0/0/0`, `5e5b8dc9a10b85c7`):** exact rational/integer audit.
