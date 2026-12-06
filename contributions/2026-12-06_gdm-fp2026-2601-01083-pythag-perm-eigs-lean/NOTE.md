# formal-papers-2026: Permutation-Invariant Integer Eigenvalues (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Michael J. W. Hall), [github:google-deepmind/formal-papers-2026/2601.01083](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01083)
- **Date (UTC):** 2026-12-06T15:58:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58efde00ab00236c`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_pythag_perm_eigs.py`](src/verify_gdm_pythag_perm_eigs.py), [`lean/GdmPythagPermEigs.lean`](lean/GdmPythagPermEigs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01083](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01083)) formalizes Michael J. W. Hall's Pythagorean permutation-invariant integer eigenvalue matrices in Lean 4.

## Our Verified Contribution

1. **Universal Pythagorean-Tuple Trace Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Permutation Integer Eigenvalue Audit (Python `0/0/0`, `58efde00ab00236c`):** exact-Q/integer verification.
