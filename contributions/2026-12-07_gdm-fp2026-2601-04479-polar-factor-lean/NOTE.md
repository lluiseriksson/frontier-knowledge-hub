# formal-papers-2026: Extremal Eigenspace & Orthonormal Polar Factor Approximations (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Ren-Cang Li), [github:google-deepmind/formal-papers-2026/2601.04479](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04479)
- **Date (UTC):** 2026-12-07T18:03:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`080d680d953aa297`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_polar_factor_eigenspace.py`](src/verify_gdm_polar_factor_eigenspace.py), [`lean/GdmPolarFactorEigenspace.lean`](lean/GdmPolarFactorEigenspace.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.04479](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04479)) formalizes Ren-Cang Li's extremal eigenspace and orthonormal polar factor approximations in Lean 4.

## Our Verified Contribution

1. **Universal Davis-Kahan Polar-Factor Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Polar Factor Subspace Audit (Python `0/0/0`, `080d680d953aa297`):** exact-Q/integer verification.
