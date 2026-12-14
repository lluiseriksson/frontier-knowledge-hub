# formal-papers-2026: Hypergraph Samplers Typical and Worst Case Behavior (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Alev-First), [github:google-deepmind/formal-papers-2026/2601.20039](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20039)
- **Date (UTC):** 2026-12-14T07:17:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1867c11adeb3c35e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_hypergraph_samplers.py`](src/verify_gdm_hypergraph_samplers.py), [`lean/GdmHypergraphSamplers.lean`](lean/GdmHypergraphSamplers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20039](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20039)) formalizes Alev and First's hypergraph samplers typical and worst-case behavior in Lean 4.

## Our Verified Contribution

1. **Universal High-Dimensional Expander Sampling Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Hypergraph Sampler Audit (Python `0/0/0`, `1867c11adeb3c35e`):** exact rational/integer audit.
