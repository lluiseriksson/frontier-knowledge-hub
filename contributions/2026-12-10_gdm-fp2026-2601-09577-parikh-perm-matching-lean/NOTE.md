# formal-papers-2026: Permutation Matching Under Parikh Budgets (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Shanto-Rahat-Hasan), [github:google-deepmind/formal-papers-2026/2601.09577](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09577)
- **Date (UTC):** 2026-12-10T05:17:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9b29b8128260097`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_parikh_perm_matching.py`](src/verify_gdm_parikh_perm_matching.py), [`lean/GdmParikhPermMatching.lean`](lean/GdmParikhPermMatching.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.09577](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.09577)) formalizes Shanto, Rahat, and Hasan's linear-time permutation matching and packing under Parikh budgets in Lean 4.

## Our Verified Contribution

1. **Universal Parikh-Vector Packing Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Parikh Permutation Matching Audit (Python `0/0/0`, `b9b29b8128260097`):** exact rational/integer audit.
