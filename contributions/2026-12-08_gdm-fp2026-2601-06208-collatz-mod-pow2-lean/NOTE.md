# formal-papers-2026: Extension of Collatz Conjecture Modulo 2^p+2^q (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Abderrahman Bouhamidi), [github:google-deepmind/formal-papers-2026/2601.06208](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06208)
- **Date (UTC):** 2026-12-08T11:31:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27a766781b2eeb2e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_collatz_mod_pow2.py`](src/verify_gdm_collatz_mod_pow2.py), [`lean/GdmCollatzModPow2.lean`](lean/GdmCollatzModPow2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06208](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06208)) formalizes Abderrahman Bouhamidi's modular Collatz extension modulo 2^p+2^q in Lean 4.

## Our Verified Contribution

1. **Universal Modular Orbit-Class Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Modular Collatz Orbit Audit (Python `0/0/0`, `27a766781b2eeb2e`):** exact-Q/integer verification.
