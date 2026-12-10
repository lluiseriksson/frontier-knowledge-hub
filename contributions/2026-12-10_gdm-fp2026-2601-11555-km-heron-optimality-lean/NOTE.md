# formal-papers-2026: Generalized (k,m) Heron Problem Optimality Conditions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Nath-Choudhary et al.), [github:google-deepmind/formal-papers-2026/2601.11555](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11555)
- **Date (UTC):** 2026-12-10T20:03:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`33fa52c72e5d5398`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_km_heron_optimality.py`](src/verify_gdm_km_heron_optimality.py), [`lean/GdmKmHeronOptimality.lean`](lean/GdmKmHeronOptimality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11555](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11555)) formalizes Nath, Choudhary et al.'s subdifferential optimality conditions for the generalized (k,m) Heron problem in Lean 4.

## Our Verified Contribution

1. **Universal Subdifferential Distance-Sum Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q (k,m) Heron Optimality Audit (Python `0/0/0`, `33fa52c72e5d5398`):** exact rational/integer audit.
