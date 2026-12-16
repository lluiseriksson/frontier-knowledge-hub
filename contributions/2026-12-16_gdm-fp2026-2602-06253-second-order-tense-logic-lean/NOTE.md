# formal-papers-2026: Second-Order Intuitionistic Tense Logic (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Becker-Das-Marin), [github:google-deepmind/formal-papers-2026/2602.06253](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06253)
- **Date (UTC):** 2026-12-16T06:57:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f046f3573b4e671`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_second_order_tense_logic.py`](src/verify_gdm_second_order_tense_logic.py), [`lean/GdmSecondOrderTenseLogic.lean`](lean/GdmSecondOrderTenseLogic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06253](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06253)) formalizes Becker, Das, and Marin's proof theory and semantics of second-order intuitionistic tense logic in Lean 4.

## Our Verified Contribution

1. **Universal Cut-Elimination Tense-Logic Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Second-Order Tense Logic Audit (Python `0/0/0`, `3f046f3573b4e671`):** exact rational/integer audit.
