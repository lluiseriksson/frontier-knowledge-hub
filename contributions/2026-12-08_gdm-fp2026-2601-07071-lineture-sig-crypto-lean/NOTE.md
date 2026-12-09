# formal-papers-2026: LINEture Signature Cryptosystem (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Khalimov-Kotukh), [github:google-deepmind/formal-papers-2026/2601.07071](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07071)
- **Date (UTC):** 2026-12-09T09:37:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5656eccf569d9622`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_lineture_sig_crypto.py`](src/verify_gdm_lineture_sig_crypto.py), [`lean/GdmLinetureSigCrypto.lean`](lean/GdmLinetureSigCrypto.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07071](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07071)) formalizes Khalimov and Kotukh's LINEture signature cryptosystem in Lean 4.

## Our Verified Contribution

1. **Universal Non-Commutative Signature Key Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q LINEture Signature Audit (Python `0/0/0`, `5656eccf569d9622`):** exact-Q/integer verification.
