# formal-papers-2026: Q_p-weighted zero-sum constants (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Paul-Paul), [github:google-deepmind/formal-papers-2026/2601.14122](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.14122)
- **Date (UTC):** 2026-12-13T04:06:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc32bde611ac18de`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_qp_weighted_zerosum.py`](src/verify_gdm_qp_weighted_zerosum.py), [`lean/GdmQpWeightedZerosum.lean`](lean/GdmQpWeightedZerosum.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.14122](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.14122)) formalizes Krishnendu and Shameek Paul's Q_p-weighted zero-sum Davenport constants in Lean 4.

## Our Verified Contribution

1. **Universal Quadratic-Residue Davenport Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Weighted Zero-Sum Audit (Python `0/0/0`, `cc32bde611ac18de`):** exact rational/integer audit.
