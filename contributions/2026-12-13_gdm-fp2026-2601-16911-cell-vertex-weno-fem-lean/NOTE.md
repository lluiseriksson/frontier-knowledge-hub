# formal-papers-2026: Cell-Vertex WENO Shock-Capturing Finite Elements (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Vedral-Kuzmin), [github:google-deepmind/formal-papers-2026/2601.16911](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16911)
- **Date (UTC):** 2026-12-13T16:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d448f26c56d0494c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_cell_vertex_weno_fem.py`](src/verify_gdm_cell_vertex_weno_fem.py), [`lean/GdmCellVertexWenoFem.lean`](lean/GdmCellVertexWenoFem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16911](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16911)) formalizes Vedral and Kuzmin's cell-vertex WENO shock-capturing finite element schemes in Lean 4.

## Our Verified Contribution

1. **Universal Convex-Limiting Quadrature Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Cell-Vertex WENO FEM Audit (Python `0/0/0`, `d448f26c56d0494c`):** exact rational/integer audit.
