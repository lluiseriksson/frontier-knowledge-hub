# formal-papers-2026: Automatic Generation of Polynomial Symmetry Breaking Constraints (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Erascu-Middeke), [github:google-deepmind/formal-papers-2026/2602.08297](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08297)
- **Date (UTC):** 2026-12-16T19:25:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc9114fa692c26d4`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_poly_sym_breaking.py`](src/verify_gdm_poly_sym_breaking.py), [`lean/GdmPolySymBreaking.lean`](lean/GdmPolySymBreaking.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.08297](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08297)) formalizes Erascu and Middeke's automatic generation of polynomial symmetry breaking constraints in Lean 4.

## Our Verified Contribution

1. **Universal Polynomial-Orbit Reduction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Polynomial Symmetry Breaking Audit (Python `0/0/0`, `bc9114fa692c26d4`):** exact rational/integer audit.
