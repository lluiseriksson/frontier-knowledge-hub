# formal-papers-2026: A turnpike property in an eigenvalue optimization problem (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kaminer-Kriecherbauer et al.), [github:google-deepmind/formal-papers-2026/2601.13756](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13756)
- **Date (UTC):** 2026-12-13T02:29:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3a63a9b5188c95a3`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_eigenvalue_opt_turnpike.py`](src/verify_gdm_eigenvalue_opt_turnpike.py), [`lean/GdmEigenvalueOptTurnpike.lean`](lean/GdmEigenvalueOptTurnpike.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.13756](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13756)) formalizes Kaminer, Kriecherbauer et al.'s exponential turnpike theorem in eigenvalue optimization in Lean 4.

## Our Verified Contribution

1. **Universal Spectral-Gap Exponential Turnpike Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Eigenvalue Turnpike Audit (Python `0/0/0`, `3a63a9b5188c95a3`):** exact rational/integer audit.
