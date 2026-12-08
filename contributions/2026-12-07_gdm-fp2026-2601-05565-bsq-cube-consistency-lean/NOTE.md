# formal-papers-2026: 3x3x3 Cube Consistency & Q3 Lattice Boussinesq Equation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Sun-Zhang-Nijhoff), [github:google-deepmind/formal-papers-2026/2601.05565](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05565)
- **Date (UTC):** 2026-12-08T00:32:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8f706f2e46d1d7c`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_bsq_cube_consistency.py`](src/verify_gdm_bsq_cube_consistency.py), [`lean/GdmBsqCubeConsistency.lean`](lean/GdmBsqCubeConsistency.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05565](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05565)) formalizes Pengyu Sun, Cheng Zhang, and Frank Nijhoff's 3x3x3 cubic consistency and Q3 analogue of the lattice Boussinesq equation in Lean 4.

## Our Verified Contribution

1. **Universal 27-Vertex Cubic Compatibility Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Lattice Boussinesq 3x3x3 Audit (Python `0/0/0`, `d8f706f2e46d1d7c`):** exact-Q/integer verification.
