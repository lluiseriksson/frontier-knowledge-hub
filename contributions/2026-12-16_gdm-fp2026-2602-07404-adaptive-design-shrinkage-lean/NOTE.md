# formal-papers-2026: Adaptive Experimental Design Using Shrinkage Estimators (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Rosenman-Hunter), [github:google-deepmind/formal-papers-2026/2602.07404](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07404)
- **Date (UTC):** 2026-12-16T14:21:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`997f59a872d2d896`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_adaptive_design_shrinkage.py`](src/verify_gdm_adaptive_design_shrinkage.py), [`lean/GdmAdaptiveDesignShrinkage.lean`](lean/GdmAdaptiveDesignShrinkage.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07404](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07404)) formalizes Rosenman and Hunter's adaptive experimental design using shrinkage estimators in Lean 4.

## Our Verified Contribution

1. **Universal James-Stein Adaptive-Allocation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Adaptive Design Shrinkage Audit (Python `0/0/0`, `997f59a872d2d896`):** exact rational/integer audit.
