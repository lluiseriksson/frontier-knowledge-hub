# formal-papers-2026: Spectral Radius of Graphs Lemmas (Constructive Lean 4.36.0 Perron Split)

- **Original Source:** Google DeepMind (formalizing Wenqian Zhang), [github:google-deepmind/formal-papers-2026/2601.00621](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00621)
- **Date (UTC):** 2026-12-06T10:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e2e9fb3b93c950d7`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_graph_spectral_radius.py`](src/verify_gdm_graph_spectral_radius.py), [`lean/GdmGraphSpectralRadius.lean`](lean/GdmGraphSpectralRadius.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00621](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00621)) formalizes Wenqian Zhang's lemmas on the spectral radius of graphs in Lean 4.

## Our Verified Contribution

1. **Universal Rayleigh-Quotient Spectral Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Graph Spectral Radius Audit (Python `0/0/0`, `e2e9fb3b93c950d7`):** exact-Q/integer verification.
