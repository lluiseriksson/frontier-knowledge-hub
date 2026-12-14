# formal-papers-2026: Topology and Geometry of ReLU Learning Space (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Nurisso-Leroy-Petri), [github:google-deepmind/formal-papers-2026/2602.00693](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00693)
- **Date (UTC):** 2026-12-14T21:57:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`34d2a541c40de687`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_relu_learning_topology.py`](src/verify_gdm_relu_learning_topology.py), [`lean/GdmReluLearningTopology.lean`](lean/GdmReluLearningTopology.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.00693](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00693)) formalizes Nurisso, Leroy, and Petri's topology and geometry of the learning space of ReLU networks in Lean 4.

## Our Verified Contribution

1. **Universal Piecewise-Linear Moduli-Space Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q ReLU Learning Space Topology Audit (Python `0/0/0`, `34d2a541c40de687`):** exact rational/integer audit.
