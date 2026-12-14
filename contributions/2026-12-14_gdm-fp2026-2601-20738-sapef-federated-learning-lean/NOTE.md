# formal-papers-2026: SA-PEF Step-Ahead Partial Error Feedback Federated Learning (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Redie-Arablouei-Werner), [github:google-deepmind/formal-papers-2026/2601.20738](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20738)
- **Date (UTC):** 2026-12-14T10:30:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d714f327b3d11c28`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_sapef_federated_learning.py`](src/verify_gdm_sapef_federated_learning.py), [`lean/GdmSapefFederatedLearning.lean`](lean/GdmSapefFederatedLearning.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20738](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20738)) formalizes Redie, Arablouei, and Werner's SA-PEF federated learning convergence in Lean 4.

## Our Verified Contribution

1. **Universal Step-Ahead Compression-Error Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q SA-PEF Federated Learning Audit (Python `0/0/0`, `d714f327b3d11c28`):** exact rational/integer audit.
