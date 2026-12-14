# formal-papers-2026: Total Positivity of Analytic Bases through Symmetric Functions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Diaz-Mainar), [github:google-deepmind/formal-papers-2026/2601.19998](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19998)
- **Date (UTC):** 2026-12-14T07:17:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aec81494cc2af97e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_total_pos_analytic_bases.py`](src/verify_gdm_total_pos_analytic_bases.py), [`lean/GdmTotalPosAnalyticBases.lean`](lean/GdmTotalPosAnalyticBases.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.19998](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19998)) formalizes Diaz and Mainar's total positivity of analytic bases through symmetric functions in Lean 4.

## Our Verified Contribution

1. **Universal Schur-Minor Total-Positivity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Analytic-Basis Total-Positivity Audit (Python `0/0/0`, `aec81494cc2af97e`):** exact rational/integer audit.
