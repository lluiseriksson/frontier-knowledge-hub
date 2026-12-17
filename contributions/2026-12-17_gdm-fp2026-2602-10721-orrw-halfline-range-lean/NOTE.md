# formal-papers-2026: Range of Once-Reinforced Random Walk on the Half-Line (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Hu-Ma-Song-Wang), [github:google-deepmind/formal-papers-2026/2602.10721](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10721)
- **Date (UTC):** 2026-12-17T15:53:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa8e11e0aba0d883`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_orrw_halfline_range.py`](src/verify_gdm_orrw_halfline_range.py), [`lean/GdmOrrwHalflineRange.lean`](lean/GdmOrrwHalflineRange.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10721](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10721)) formalizes Hu, Ma, Song, and Wang's range of once-reinforced random walk on the half-line in Lean 4.

## Our Verified Contribution

1. **Universal Reinforced-Walk Excursion Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Half-Line ORRW Range Audit (Python `0/0/0`, `aa8e11e0aba0d883`):** exact rational/integer audit.
