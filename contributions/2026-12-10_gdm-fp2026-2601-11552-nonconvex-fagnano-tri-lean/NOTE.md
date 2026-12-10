# formal-papers-2026: Minimal Perimeter Triangle in Nonconvex Quadrangle (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Nath-Choudhary), [github:google-deepmind/formal-papers-2026/2601.11552](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11552)
- **Date (UTC):** 2026-12-10T20:03:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d59abf888a1cd204`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nonconvex_fagnano_tri.py`](src/verify_gdm_nonconvex_fagnano_tri.py), [`lean/GdmNonconvexFagnanoTri.lean`](lean/GdmNonconvexFagnanoTri.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11552](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11552)) formalizes Nath and Choudhary's generalized Fagnano minimal-perimeter triangle theorem in nonconvex quadrangles in Lean 4.

## Our Verified Contribution

1. **Universal Reflected Geodesic Perimeter Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Nonconvex Fagnano Triangle Audit (Python `0/0/0`, `d59abf888a1cd204`):** exact rational/integer audit.
