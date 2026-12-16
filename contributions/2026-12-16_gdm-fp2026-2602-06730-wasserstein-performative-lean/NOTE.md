# formal-papers-2026: Wasserstein Robust Performative Prediction (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wang-Wang-Johansson), [github:google-deepmind/formal-papers-2026/2602.06730](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06730)
- **Date (UTC):** 2026-12-16T06:57:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a29add244abd3d6`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_wasserstein_performative.py`](src/verify_gdm_wasserstein_performative.py), [`lean/GdmWassersteinPerformative.lean`](lean/GdmWassersteinPerformative.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06730](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06730)) formalizes Wang, Wang, and Johansson's Wasserstein robust performative prediction via Lagrangian relaxation in Lean 4.

## Our Verified Contribution

1. **Universal Distributionally-Robust Performative Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Wasserstein Performative Prediction Audit (Python `0/0/0`, `1a29add244abd3d6`):** exact rational/integer audit.
