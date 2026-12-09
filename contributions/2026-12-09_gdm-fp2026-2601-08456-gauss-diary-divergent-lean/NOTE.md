# formal-papers-2026: Divergent Series in Gauss's Diary and Extensions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kiyoshi Sogo), [github:google-deepmind/formal-papers-2026/2601.08456](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08456)
- **Date (UTC):** 2026-12-09T22:20:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0093abe09e506fa6`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gauss_diary_divergent.py`](src/verify_gdm_gauss_diary_divergent.py), [`lean/GdmGaussDiaryDivergent.lean`](lean/GdmGaussDiaryDivergent.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08456](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08456)) formalizes Kiyoshi Sogo's summability analysis of divergent series in Gauss's diary in Lean 4.

## Our Verified Contribution

1. **Universal Euler-Borel Summability Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Gauss Diary Divergent Audit (Python `0/0/0`, `0093abe09e506fa6`):** exact rational/integer audit.
