# formal-papers-2026: Primal-Dual Algorithms for Quadratic Abstract Convex Functions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bednarczuk-Tran), [github:google-deepmind/formal-papers-2026/2601.07076](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07076)
- **Date (UTC):** 2026-12-09T09:37:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1772786e90dae0fc`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_quad_abstract_pd.py`](src/verify_gdm_quad_abstract_pd.py), [`lean/GdmQuadAbstractPd.lean`](lean/GdmQuadAbstractPd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07076](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07076)) formalizes Bednarczuk and Tran's primal-dual algorithms for abstract convex functions relative to quadratics in Lean 4.

## Our Verified Contribution

1. **Universal Phi-Conjugate Duality Gap Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Quadratic Abstract-Convex Audit (Python `0/0/0`, `1772786e90dae0fc`):** exact-Q/integer verification.
