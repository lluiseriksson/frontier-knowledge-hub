# formal-papers-2026: Two-Strain Dengue Secondary-Infection Stability (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gürbüz-Gökçe-Chávez-Götz), [github:google-deepmind/formal-papers-2026/2601.07403](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07403)
- **Date (UTC):** 2026-12-09T15:13:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3cb294e6de0bf6a3`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_two_strain_dengue.py`](src/verify_gdm_two_strain_dengue.py), [`lean/GdmTwoStrainDengue.lean`](lean/GdmTwoStrainDengue.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07403](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07403)) formalizes the two-strain dengue epidemic model with increased secondary-infection mortality in Lean 4.

## Our Verified Contribution

1. **Universal Compartmental Reproduction Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Two-Strain Dengue Equilibrium Audit (Python `0/0/0`, `3cb294e6de0bf6a3`):** exact rational/integer audit.
