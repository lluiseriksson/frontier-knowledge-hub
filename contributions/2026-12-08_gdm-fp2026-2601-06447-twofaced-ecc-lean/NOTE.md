# formal-papers-2026: Error Correction via Two-Faced Processes (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Boris Ryabko), [github:google-deepmind/formal-papers-2026/2601.06447](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06447)
- **Date (UTC):** 2026-12-08T11:31:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38ca3968915928d8`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_twofaced_ecc.py`](src/verify_gdm_twofaced_ecc.py), [`lean/GdmTwofacedEcc.lean`](lean/GdmTwofacedEcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06447](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06447)) formalizes Boris Ryabko's two-faced stochastic error correction methods in Lean 4.

## Our Verified Contribution

1. **Universal Channel Redundancy-Rate Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Two-Faced ECC Rate Audit (Python `0/0/0`, `38ca3968915928d8`):** exact-Q/integer verification.
