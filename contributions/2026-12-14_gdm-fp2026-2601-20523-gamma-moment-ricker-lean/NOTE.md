# formal-papers-2026: Gamma Moment Closure for the Stochastic Ricker Equation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wang-Wang), [github:google-deepmind/formal-papers-2026/2601.20523](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20523)
- **Date (UTC):** 2026-12-14T08:53:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8c4bc1514edbc7e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gamma_moment_ricker.py`](src/verify_gdm_gamma_moment_ricker.py), [`lean/GdmGammaMomentRicker.lean`](lean/GdmGammaMomentRicker.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20523](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20523)) formalizes Haiyan and Melinda Wang's Gamma moment closure uniqueness for the stochastic Ricker equation in Lean 4.

## Our Verified Contribution

1. **Universal Gamma-Closure Fixed-Point Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Gamma Moment Closure Ricker Audit (Python `0/0/0`, `b8c4bc1514edbc7e`):** exact rational/integer audit.
