# formal-papers-2026: Algebraic Farkas Lemma and Strong Duality for Perturbed Conic LP (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Khanh-Khoa-Mo), [github:google-deepmind/formal-papers-2026/2601.10390](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10390)
- **Date (UTC):** 2026-12-10T08:34:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`92340209789ae9e0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_algebraic_farkas_conic.py`](src/verify_gdm_algebraic_farkas_conic.py), [`lean/GdmAlgebraicFarkasConic.lean`](lean/GdmAlgebraicFarkasConic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10390](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10390)) formalizes Khanh, Khoa, and Mo's algebraic Farkas lemma and strong duality for perturbed conic linear programming in Lean 4.

## Our Verified Contribution

1. **Universal Conic-Duality Feasibility Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Conic Farkas Duality Audit (Python `0/0/0`, `92340209789ae9e0`):** exact rational/integer audit.
