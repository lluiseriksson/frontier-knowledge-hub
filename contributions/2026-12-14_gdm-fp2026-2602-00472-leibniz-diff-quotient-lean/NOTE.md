# formal-papers-2026: Leibniz Rule for Difference Quotient (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kim-Kim), [github:google-deepmind/formal-papers-2026/2602.00472](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00472)
- **Date (UTC):** 2026-12-14T21:57:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7680bb067e7f3dfe`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_leibniz_diff_quotient.py`](src/verify_gdm_leibniz_diff_quotient.py), [`lean/GdmLeibnizDiffQuotient.lean`](lean/GdmLeibnizDiffQuotient.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.00472](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00472)) formalizes Kim and Kim's note on the Leibniz rule for difference quotients in Lean 4.

## Our Verified Contribution

1. **Universal Finite-Difference Leibniz Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Leibniz Difference Quotient Audit (Python `0/0/0`, `7680bb067e7f3dfe`):** exact rational/integer audit.
