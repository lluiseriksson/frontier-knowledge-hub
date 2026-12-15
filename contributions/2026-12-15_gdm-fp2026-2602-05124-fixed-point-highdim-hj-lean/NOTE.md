# formal-papers-2026: Scalable Fixed-Point High-Dimensional Hamilton-Jacobi (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Park-Osher), [github:google-deepmind/formal-papers-2026/2602.05124](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05124)
- **Date (UTC):** 2026-12-15T21:20:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3389fbb651008793`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_fixed_point_highdim_hj.py`](src/verify_gdm_fixed_point_highdim_hj.py), [`lean/GdmFixedPointHighdimHj.lean`](lean/GdmFixedPointHighdimHj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05124](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05124)) formalizes Park and Osher's scalable fixed-point framework for high-dimensional Hamilton-Jacobi equations in Lean 4.

## Our Verified Contribution

1. **Universal Hopf-Lax Fixed-Point Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q High-Dimensional Hamilton-Jacobi Audit (Python `0/0/0`, `3389fbb651008793`):** exact rational/integer audit.
