# formal-papers-2026: Inapproximability of Counting Permutation Patterns (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Michal Opler), [github:google-deepmind/formal-papers-2026/2601.05166](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05166)
- **Date (UTC):** 2026-12-07T21:18:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5a415404c350575`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_perm_pattern_count_hard.py`](src/verify_gdm_perm_pattern_count_hard.py), [`lean/GdmPermPatternCountHard.lean`](lean/GdmPermPatternCountHard.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05166](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05166)) formalizes Michal Opler's inapproximability of counting permutation patterns in Lean 4.

## Our Verified Contribution

1. **Universal ETH/#P-Hard Pattern-Counting Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Permutation Pattern Inapproximability Audit (Python `0/0/0`, `f5a415404c350575`):** exact-Q/integer verification.
