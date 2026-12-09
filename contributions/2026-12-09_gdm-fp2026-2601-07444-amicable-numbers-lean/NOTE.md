# formal-papers-2026: Formalization of Amicable Numbers Theory (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chen-Tang-Zhan), [github:google-deepmind/formal-papers-2026/2601.07444](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07444)
- **Date (UTC):** 2026-12-09T15:13:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e08a2c61bf9fe91`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_amicable_numbers.py`](src/verify_gdm_amicable_numbers.py), [`lean/GdmAmicableNumbers.lean`](lean/GdmAmicableNumbers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07444](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07444)) formalizes Chen, Tang, and Zhan's theory of amicable numbers and aliquot pairs in Lean 4.

## Our Verified Contribution

1. **Universal Aliquot Proper-Divisor Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Amicable Numbers Divisor Audit (Python `0/0/0`, `3e08a2c61bf9fe91`):** exact rational/integer audit.
