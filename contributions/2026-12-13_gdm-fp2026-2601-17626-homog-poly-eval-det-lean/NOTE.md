# formal-papers-2026: Determinants of Homogeneous Polynomial Evaluation Matrices (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Jitman-Rungrottheera), [github:google-deepmind/formal-papers-2026/2601.17626](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17626)
- **Date (UTC):** 2026-12-13T21:47:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`43ec6b0eb52377ba`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_homog_poly_eval_det.py`](src/verify_gdm_homog_poly_eval_det.py), [`lean/GdmHomogPolyEvalDet.lean`](lean/GdmHomogPolyEvalDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17626](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17626)) formalizes Jitman and Rungrottheera's explicit determinants of homogeneous polynomial evaluation matrices in Lean 4.

## Our Verified Contribution

1. **Universal Vandermonde-Homogeneous Determinant Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Homogeneous Poly Evaluation Det Audit (Python `0/0/0`, `43ec6b0eb52377ba`):** exact rational/integer audit.
