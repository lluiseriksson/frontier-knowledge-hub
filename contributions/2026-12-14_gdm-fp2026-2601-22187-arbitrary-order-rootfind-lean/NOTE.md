# formal-papers-2026: Root Finding Method with Arbitrary Order of Convergence (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Alois Schiessl), [github:google-deepmind/formal-papers-2026/2601.22187](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22187)
- **Date (UTC):** 2026-12-14T15:25:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4f3b7c53e01cef4c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_arbitrary_order_rootfind.py`](src/verify_gdm_arbitrary_order_rootfind.py), [`lean/GdmArbitraryOrderRootfind.lean`](lean/GdmArbitraryOrderRootfind.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.22187](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22187)) formalizes Alois Schiessl's arbitrary-order root finding method in Lean 4.

## Our Verified Contribution

1. **Universal Taylor-Order Root-Contraction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Arbitrary-Order Root-Finding Audit (Python `0/0/0`, `4f3b7c53e01cef4c`):** exact rational/integer audit.
