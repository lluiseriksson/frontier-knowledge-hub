# formal-papers-2026: Sampling 2D Isometric Tensor Network States (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dektor-Dumitrescu-Yang), [github:google-deepmind/formal-papers-2026/2602.02245](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02245)
- **Date (UTC):** 2026-12-15T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8c50848408566067`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_isometric_tns_sampling.py`](src/verify_gdm_isometric_tns_sampling.py), [`lean/GdmIsometricTnsSampling.lean`](lean/GdmIsometricTnsSampling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.02245](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02245)) formalizes Dektor, Dumitrescu, and Yang's sampling of two-dimensional isometric tensor network states in Lean 4.

## Our Verified Contribution

1. **Universal Isometric-Contraction Sampling Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Isometric TNS Sampling Audit (Python `0/0/0`, `8c50848408566067`):** exact rational/integer audit.
