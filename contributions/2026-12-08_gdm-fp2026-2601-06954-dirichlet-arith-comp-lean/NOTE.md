# formal-papers-2026: Arithmetic Complexity of Dirichlet Problem Solutions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Boche-Pohl-Poor), [github:google-deepmind/formal-papers-2026/2601.06954](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06954)
- **Date (UTC):** 2026-12-09T09:37:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c038add48d2b7d55`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dirichlet_arith_comp.py`](src/verify_gdm_dirichlet_arith_comp.py), [`lean/GdmDirichletArithComp.lean`](lean/GdmDirichletArithComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06954](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06954)) formalizes Boche, Pohl, and Poor's arithmetic complexity of Dirichlet problem solutions in Lean 4.

## Our Verified Contribution

1. **Universal Computable-Analysis Error Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Dirichlet Complexity Audit (Python `0/0/0`, `c038add48d2b7d55`):** exact-Q/integer verification.
