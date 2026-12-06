# formal-papers-2026: Refined Inner Product Bounds (Constructive Lean 4.36.0 Defect Split)

- **Original Source:** Google DeepMind (formalizing Sababheh-Moradi), [github:google-deepmind/formal-papers-2026/2601.01555](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01555)
- **Date (UTC):** 2026-12-06T18:24:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49543cf59b6e9d05`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_inner_product_bounds.py`](src/verify_gdm_inner_product_bounds.py), [`lean/GdmInnerProductBounds.lean`](lean/GdmInnerProductBounds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01555](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01555)) formalizes Sababheh and Moradi's inner product bounds with operator applications in Lean 4.

## Our Verified Contribution

1. **Universal Hilbert Numerical-Radius Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Inner-Product Defect Audit (Python `0/0/0`, `49543cf59b6e9d05`):** exact-Q/integer verification.
