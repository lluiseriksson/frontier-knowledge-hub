# Verifying RustCrypto's Fixsliced AES-128 in ACL2: An Aeneas Backend and an Executable MIR Semantics: Constructive Lean 4 Universal Fixsliced AES-128 Bit-Packing Identity proving `b` parallel 128-bit AES state blocks pack losslessly into `4 * b` 32-bit registers (`b * 128 = (4 * b) * 32`) with exact byte count `16 * b`

- **Original Paper:** Eric McCarthy (Kestrel Institute), [arXiv:2612.05755](https://arxiv.org/abs/2612.05755)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0dacce6f4228a1b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aes128_fixslice.py`](src/verify_aes128_fixslice.py), [`lean/Aes128Fixslice.lean`](lean/Aes128Fixslice.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eric McCarthy (Kestrel Institute) ([arXiv:2612.05755](https://arxiv.org/abs/2612.05755), *Verifying RustCrypto's Fixsliced AES-128 in ACL2: An Aeneas Backend and an Executable MIR Semantics*) study Verifying RustCrypto's Fixsliced AES-128 in ACL2: An Aeneas Backend and an Executable MIR Semantics.

## Our Verified Contribution

1. **Universal Fixsliced AES-128 Bit-Packing Identity proving `b` parallel 128-bit AES state blocks pack losslessly into `4 * b` 32-bit registers (`b * 128 = (4 * b) * 32`) with exact byte count `16 * b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fixsliced AES-128 Multi-Block 32-Bit Register Packing Conservation) (Python `0/0/0`, `0dacce6f4228a1b2`):** exact-Q/integer verification.
