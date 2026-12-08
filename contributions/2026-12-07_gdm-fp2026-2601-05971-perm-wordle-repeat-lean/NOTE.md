# formal-papers-2026: Repetition in Permutation Wordle (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Aurora Hiveley), [github:google-deepmind/formal-papers-2026/2601.05971](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05971)
- **Date (UTC):** 2026-12-08T07:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe66d576241ccc2e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_perm_wordle_repeat.py`](src/verify_gdm_perm_wordle_repeat.py), [`lean/GdmPermWordleRepeat.lean`](lean/GdmPermWordleRepeat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05971](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05971)) formalizes Aurora Hiveley's cyclic-shift repetition analysis in permutation Wordle in Lean 4.

## Our Verified Contribution

1. **Universal Cyclic-Shift Information Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Permutation Wordle Audit (Python `0/0/0`, `fe66d576241ccc2e`):** exact-Q/integer verification.
