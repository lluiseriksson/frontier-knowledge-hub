# formal-papers-2026: Apollonius Problem for Oriented Circles (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Alexey Kurnosenko), [github:google-deepmind/formal-papers-2026/2601.05795](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05795)
- **Date (UTC):** 2026-12-08T04:03:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e7b63335fe90c2f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_apollonius_oriented.py`](src/verify_gdm_apollonius_oriented.py), [`lean/GdmApolloniusOriented.lean`](lean/GdmApolloniusOriented.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05795](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05795)) formalizes Alexey Kurnosenko's oriented-circle Apollonius inversive invariant characterization in Lean 4.

## Our Verified Contribution

1. **Universal Oriented-Tangency Discriminant Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Oriented-Circle Apollonius Audit (Python `0/0/0`, `1e7b63335fe90c2f`):** exact-Q/integer verification.
