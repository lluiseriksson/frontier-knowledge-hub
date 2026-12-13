# formal-papers-2026: Multi-Input Ciphertext Multiplication for Homomorphic Encryption (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Akherati-Zhang), [github:google-deepmind/formal-papers-2026/2601.15401](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15401)
- **Date (UTC):** 2026-12-13T08:07:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cdd2ae95b19ddb1f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_homomorphic_multiinput_mul.py`](src/verify_gdm_homomorphic_multiinput_mul.py), [`lean/GdmHomomorphicMultiinputMul.lean`](lean/GdmHomomorphicMultiinputMul.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15401](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15401)) formalizes Akherati and Zhang's multi-input homomorphic ciphertext multiplication in Lean 4.

## Our Verified Contribution

1. **Universal Noise-Budget Modulus Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Homomorphic Multi-Input Mul Audit (Python `0/0/0`, `cdd2ae95b19ddb1f`):** exact rational/integer audit.
