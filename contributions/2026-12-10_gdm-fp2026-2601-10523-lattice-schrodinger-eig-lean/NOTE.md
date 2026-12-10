# formal-papers-2026: Eigenvalue Inequalities for the Schrodinger Operator on Integer Lattices (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wentao Liu), [github:google-deepmind/formal-papers-2026/2601.10523](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10523)
- **Date (UTC):** 2026-12-10T08:34:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2bb40744d1711ef`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_lattice_schrodinger_eig.py`](src/verify_gdm_lattice_schrodinger_eig.py), [`lean/GdmLatticeSchrodingerEig.lean`](lean/GdmLatticeSchrodingerEig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10523](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10523)) formalizes Wentao Liu's eigenvalue inequalities for lattice Schrodinger operators in Lean 4.

## Our Verified Contribution

1. **Universal Discrete-Laplacian Spectral Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Lattice Schrodinger Eigenvalue Audit (Python `0/0/0`, `e2bb40744d1711ef`):** exact rational/integer audit.
