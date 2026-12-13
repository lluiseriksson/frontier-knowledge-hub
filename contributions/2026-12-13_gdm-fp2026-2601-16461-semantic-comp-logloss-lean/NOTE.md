# formal-papers-2026: Log-Likelihood Loss for Semantic Compression (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Yadav-Song-Shkel), [github:google-deepmind/formal-papers-2026/2601.16461](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16461)
- **Date (UTC):** 2026-12-13T14:07:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3efec7935f976f5e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_semantic_comp_logloss.py`](src/verify_gdm_semantic_comp_logloss.py), [`lean/GdmSemanticCompLogloss.lean`](lean/GdmSemanticCompLogloss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16461](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16461)) formalizes Yadav, Song, and Shkel's log-likelihood loss for semantic compression in Lean 4.

## Our Verified Contribution

1. **Universal Rate-Distortion Semantic Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Semantic Compression Log-Loss Audit (Python `0/0/0`, `3efec7935f976f5e`):** exact rational/integer audit.
