# formal-papers-2026: Elementary proofs of ring commutativity theorems (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kinyon-MacHale), [github:google-deepmind/formal-papers-2026/2601.12599](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12599)
- **Date (UTC):** 2026-12-11T09:38:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7415fa3994f00fc8`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ring_commutativity_elem.py`](src/verify_gdm_ring_commutativity_elem.py), [`lean/GdmRingCommutativityElem.lean`](lean/GdmRingCommutativityElem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12599](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12599)) formalizes Kinyon and MacHale's equational elementary proofs of ring commutativity theorems in Lean 4.

## Our Verified Contribution

1. **Universal Jacobson-Herstein Commutator Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Ring Commutativity Audit (Python `0/0/0`, `7415fa3994f00fc8`):** exact rational/integer audit.
