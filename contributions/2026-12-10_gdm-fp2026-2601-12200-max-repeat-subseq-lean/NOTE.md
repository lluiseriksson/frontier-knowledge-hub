# formal-papers-2026: Computing Maximal Repeating Subsequences in a String (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gong-Liyanage et al.), [github:google-deepmind/formal-papers-2026/2601.12200](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12200)
- **Date (UTC):** 2026-12-11T07:17:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a75d9d34253e6d3f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_max_repeat_subseq.py`](src/verify_gdm_max_repeat_subseq.py), [`lean/GdmMaxRepeatSubseq.lean`](lean/GdmMaxRepeatSubseq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12200](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12200)) formalizes Gong, Liyanage et al.'s algorithms for computing maximal repeating subsequences in strings in Lean 4.

## Our Verified Contribution

1. **Universal Suffix-Automaton Witness Length Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Maximal Repeating Subsequence Audit (Python `0/0/0`, `a75d9d34253e6d3f`):** exact rational/integer audit.
