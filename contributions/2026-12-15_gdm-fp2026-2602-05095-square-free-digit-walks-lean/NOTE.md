# formal-papers-2026: Dead Ends in Square-Free Digit Walks (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Chen-Cummins-Eltschig), [github:google-deepmind/formal-papers-2026/2602.05095](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05095)
- **Date (UTC):** 2026-12-15T21:20:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e9986c8bd706233`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_square_free_digit_walks.py`](src/verify_gdm_square_free_digit_walks.py), [`lean/GdmSquareFreeDigitWalks.lean`](lean/GdmSquareFreeDigitWalks.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05095](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05095)) formalizes Chen, Cummins, and Eltschig's dead ends in square-free digit walks in Lean 4.

## Our Verified Contribution

1. **Universal Combinatorial-Word Dead-End Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Square-Free Digit Walks Audit (Python `0/0/0`, `5e9986c8bd706233`):** exact rational/integer audit.
