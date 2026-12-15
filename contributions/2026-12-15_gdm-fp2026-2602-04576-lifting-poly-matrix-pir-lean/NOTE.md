# formal-papers-2026: Lifting Polynomial Matrix Equations to Complete Local PIRs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Panja-Roy-Singh), [github:google-deepmind/formal-papers-2026/2602.04576](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04576)
- **Date (UTC):** 2026-12-15T16:52:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7553c3c295994596`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_lifting_poly_matrix_pir.py`](src/verify_gdm_lifting_poly_matrix_pir.py), [`lean/GdmLiftingPolyMatrixPir.lean`](lean/GdmLiftingPolyMatrixPir.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04576](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04576)) formalizes Panja, Roy, and Singh's lifting of polynomial matrix equation solutions to complete local PIRs in Lean 4.

## Our Verified Contribution

1. **Universal Hensel-Matrix Lifting Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Polynomial Matrix Lifting Audit (Python `0/0/0`, `7553c3c295994596`):** exact rational/integer audit.
