# formal-papers-2026: Spectral theory for Markov chains with stochastic bidiagonal factorization (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Branquinho et al.), [github:google-deepmind/formal-papers-2026/2601.10890](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10890)
- **Date (UTC):** 2026-12-10T14:16:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`255115894645ca0e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_bidiagonal_markov_spectral.py`](src/verify_gdm_bidiagonal_markov_spectral.py), [`lean/GdmBidiagonalMarkovSpectral.lean`](lean/GdmBidiagonalMarkovSpectral.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10890](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10890)) formalizes Branquinho et al.'s spectral theory for Markov chains admitting a stochastic bidiagonal factorization in Lean 4.

## Our Verified Contribution

1. **Universal Karlin-McGregor Spectral Gap Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Bidiagonal Markov Spectral Audit (Python `0/0/0`, `255115894645ca0e`):** exact rational/integer audit.
