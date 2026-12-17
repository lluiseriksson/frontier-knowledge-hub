# formal-papers-2026: Catastrophic Failure of High-Dim k-Means vs Hartigan (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Lederman-SilvaSanchez-Chen-Mordant), [github:google-deepmind/formal-papers-2026/2602.09936](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09936)
- **Date (UTC):** 2026-12-17T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7b951ba39aa62a2`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_highdim_kmeans_hartigan.py`](src/verify_gdm_highdim_kmeans_hartigan.py), [`lean/GdmHighdimKmeansHartigan.lean`](lean/GdmHighdimKmeansHartigan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.09936](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.09936)) formalizes Lederman, Silva-Sanchez, Chen, and Mordant's high-dimensional k-means failure and Hartigan's avoidance in Lean 4.

## Our Verified Contribution

1. **Universal High-Dimensional Clustering-Swap Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q High-Dim k-Means vs Hartigan Audit (Python `0/0/0`, `d7b951ba39aa62a2`):** exact rational/integer audit.
