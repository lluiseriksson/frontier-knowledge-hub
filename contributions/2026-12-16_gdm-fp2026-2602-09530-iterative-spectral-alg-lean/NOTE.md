# formal-papers-2026: Learning to Discover Iterative Spectral Algorithms (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Liu-Balabanov-Yang-Mahoney), [github:google-deepmind/formal-papers-2026/2602.09530](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09530)
- **Date (UTC):** 2026-12-17T03:37:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a2086689e1ad6177`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_iterative_spectral_alg.py`](src/verify_gdm_iterative_spectral_alg.py), [`lean/GdmIterativeSpectralAlg.lean`](lean/GdmIterativeSpectralAlg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.09530](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09530)) formalizes Liu, Balabanov, Yang, and Mahoney's learning to discover iterative spectral algorithms in Lean 4.

## Our Verified Contribution

1. **Universal Krylov-Spectral Discovery Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Iterative Spectral Algorithm Audit (Python `0/0/0`, `a2086689e1ad6177`):** exact rational/integer audit.
