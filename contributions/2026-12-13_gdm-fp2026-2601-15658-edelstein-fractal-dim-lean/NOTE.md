# formal-papers-2026: Box-Counting Dimension of Edelstein Fractal Interpolation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Aiswarya-Prasad), [github:google-deepmind/formal-papers-2026/2601.15658](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15658)
- **Date (UTC):** 2026-12-13T09:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1538314e038b9b8c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_edelstein_fractal_dim.py`](src/verify_gdm_edelstein_fractal_dim.py), [`lean/GdmEdelsteinFractalDim.lean`](lean/GdmEdelsteinFractalDim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15658](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15658)) formalizes Aiswarya and Prasad's box-counting dimension for hidden-variable fractal interpolation functions in Lean 4.

## Our Verified Contribution

1. **Universal Box-Counting Cover Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Edelstein Fractal Dimension Audit (Python `0/0/0`, `1538314e038b9b8c`):** exact rational/integer audit.
