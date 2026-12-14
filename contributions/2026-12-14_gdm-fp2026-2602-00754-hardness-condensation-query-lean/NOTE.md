# formal-papers-2026: Bounds for Hardness Condensation in the Query Model (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kayal-Mittal-Nalli), [github:google-deepmind/formal-papers-2026/2602.00754](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00754)
- **Date (UTC):** 2026-12-14T21:57:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a5269852310c96f4`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_hardness_condensation_query.py`](src/verify_gdm_hardness_condensation_query.py), [`lean/GdmHardnessCondensationQuery.lean`](lean/GdmHardnessCondensationQuery.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.00754](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00754)) formalizes Kayal, Mittal, and Nalli's bounds for hardness condensation in the query model in Lean 4.

## Our Verified Contribution

1. **Universal Decision-Tree Query-Condensation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Query Hardness Condensation Audit (Python `0/0/0`, `a5269852310c96f4`):** exact rational/integer audit.
