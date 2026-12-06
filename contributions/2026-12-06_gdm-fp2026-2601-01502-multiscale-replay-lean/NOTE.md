# formal-papers-2026: Multiscale Replay for Markovian SVIs (Constructive Lean 4.36.0 Mixing Split)

- **Original Source:** Google DeepMind (formalizing Nakul-Li-Pananjady), [github:google-deepmind/formal-papers-2026/2601.01502](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01502)
- **Date (UTC):** 2026-12-06T18:24:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3dd680ce3fa43b86`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_multiscale_replay_svi.py`](src/verify_gdm_multiscale_replay_svi.py), [`lean/GdmMultiscaleReplaySvi.lean`](lean/GdmMultiscaleReplaySvi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01502](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01502)) formalizes Nakul, Li, and Pananjady's multiscale replay for stochastic variational inequalities in Lean 4.

## Our Verified Contribution

1. **Universal Ergodic Mixing-Buffer Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Multiscale Markovian Replay Audit (Python `0/0/0`, `3dd680ce3fa43b86`):** exact-Q/integer verification.
