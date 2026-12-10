# formal-papers-2026: Algebraic Structure of Linear Code Support Enumerators (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kenjale-Garge), [github:google-deepmind/formal-papers-2026/2601.08744](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08744)
- **Date (UTC):** 2026-12-10T01:59:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`686f35b18d8eb168`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_support_enumerator_codes.py`](src/verify_gdm_support_enumerator_codes.py), [`lean/GdmSupportEnumeratorCodes.lean`](lean/GdmSupportEnumeratorCodes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.08744](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.08744)) formalizes Kenjale and Garge's algebraic structure for support enumerators of linear codes in Lean 4.

## Our Verified Contribution

1. **Universal MacWilliams Generalized-Weight Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Support Enumerator Audit (Python `0/0/0`, `686f35b18d8eb168`):** exact rational/integer audit.
