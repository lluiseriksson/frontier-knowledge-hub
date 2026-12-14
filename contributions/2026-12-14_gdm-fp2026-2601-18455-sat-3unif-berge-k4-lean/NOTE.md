# formal-papers-2026: Saturation Numbers for 3-Uniform Berge-K4 (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chen-He-Xie), [github:google-deepmind/formal-papers-2026/2601.18455](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18455)
- **Date (UTC):** 2026-12-14T02:56:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`133fd2f3003e335e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_sat_3unif_berge_k4.py`](src/verify_gdm_sat_3unif_berge_k4.py), [`lean/GdmSat3unifBergeK4.lean`](lean/GdmSat3unifBergeK4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.18455](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18455)) formalizes Chen, He, and Xie's saturation numbers for 3-uniform Berge-K4 in Lean 4.

## Our Verified Contribution

1. **Universal Hypergraph Berge-Saturation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q 3-Uniform Berge-K4 Saturation Audit (Python `0/0/0`, `133fd2f3003e335e`):** exact rational/integer audit.
