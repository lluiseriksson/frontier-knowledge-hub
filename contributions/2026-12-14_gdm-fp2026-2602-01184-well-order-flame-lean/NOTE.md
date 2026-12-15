# formal-papers-2026: Well-Order a Flame (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Janko-Joo), [github:google-deepmind/formal-papers-2026/2602.01184](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01184)
- **Date (UTC):** 2026-12-15T01:11:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f4d17cb999b9a93`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_well_order_flame.py`](src/verify_gdm_well_order_flame.py), [`lean/GdmWellOrderFlame.lean`](lean/GdmWellOrderFlame.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.01184](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01184)) formalizes Janko and Joo's well-ordering theorem for flames in Lean 4.

## Our Verified Contribution

1. **Universal Infinite-Digraph Flame-Order Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Well-Order Flame Audit (Python `0/0/0`, `5f4d17cb999b9a93`):** exact rational/integer audit.
