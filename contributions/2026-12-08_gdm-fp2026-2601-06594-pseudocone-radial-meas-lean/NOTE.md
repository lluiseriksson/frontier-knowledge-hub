# formal-papers-2026: Radial Measures of Pseudo-Cones (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Rolf Schneider), [github:google-deepmind/formal-papers-2026/2601.06594](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06594)
- **Date (UTC):** 2026-12-08T18:56:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`af3393a66c17bbc8`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_pseudocone_radial_meas.py`](src/verify_gdm_pseudocone_radial_meas.py), [`lean/GdmPseudoconeRadialMeas.lean`](lean/GdmPseudoconeRadialMeas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06594](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06594)) formalizes Rolf Schneider's radial measures of pseudo-cones in Lean 4.

## Our Verified Contribution

1. **Universal Convex-Conic Measure Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Pseudo-Cone Radial Measure Audit (Python `0/0/0`, `af3393a66c17bbc8`):** exact-Q/integer verification.
