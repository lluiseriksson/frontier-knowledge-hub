# formal-papers-2026: General Multiplication Theorem for Multivariate Hermite Polynomials (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Alistair Shilton), [github:google-deepmind/formal-papers-2026/2601.19954](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19954)
- **Date (UTC):** 2026-12-14T07:17:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`865279423a87fe2f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_multivar_hermite_mul.py`](src/verify_gdm_multivar_hermite_mul.py), [`lean/GdmMultivarHermiteMul.lean`](lean/GdmMultivarHermiteMul.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.19954](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.19954)) formalizes Alistair Shilton's multiplication theorem for multivariate Hermite polynomials in Lean 4.

## Our Verified Contribution

1. **Universal Hermite-Scaling Expansion Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Multivariate Hermite Multiplication Audit (Python `0/0/0`, `865279423a87fe2f`):** exact rational/integer audit.
