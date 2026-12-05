# Cryptanalysis of double-LIP and LIP-Based Blind Signatures (iacr:2026/722, Hinman-Kuchta-Sica): Constructive Lean 4.36.0 Isometry Witness Split

- **Original Source:** Caden Hinman, Veronika Kuchta, Francesco Sica, [iacr:2026/722](https://eprint.iacr.org/2026/722)
- **Date (UTC):** 2026-12-05T21:49:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1fc6b6cbeaf5ad60`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lip_blind_sig_crypt.py`](src/verify_lip_blind_sig_crypt.py), [`lean/LipBlindSigCrypt.lean`](lean/LipBlindSigCrypt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Caden Hinman, Veronika Kuchta, and Francesco Sica ([iacr:2026/722](https://eprint.iacr.org/2026/722), *Misusing the Lattice Isomorphism Problem*) cryptanalyze double-LIP and build LIP blind signatures.

## Our Verified Contribution

1. **Universal Gram-Matrix Isometry Witness Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q LIP Blind Signature Hardness Audit (Python `0/0/0`, `1fc6b6cbeaf5ad60`):** exact-Q/integer verification.
