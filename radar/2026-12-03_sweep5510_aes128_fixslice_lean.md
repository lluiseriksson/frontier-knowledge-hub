# Sweep #5510 — Verifying RustCrypto's Fixsliced AES-128 in ACL2: An Aeneas Backend and an Executable MIR Semantics: Constructive Lean 4 Universal Fixsliced AES-128 Bit-Packing Identity proving `b` parallel 128-bit AES state blocks pack losslessly into `4 * b` 32-bit registers (`b * 128 = (4 * b) * 32`) with exact byte count `16 * b` (`arXiv:2612.05755`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Eric McCarthy (Kestrel Institute) ([arXiv:2612.05755](https://arxiv.org/abs/2612.05755))
- **Contribution:** `contributions/2026-12-04_aes128-fixslice-lean` (#5346)
- **Verification:** Python `0/0/0` (`0dacce6f4228a1b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Fixsliced AES-128 Bit-Packing Identity proving `b` parallel 128-bit AES state blocks pack losslessly into `4 * b` 32-bit registers (`b * 128 = (4 * b) * 32`) with exact byte count `16 * b` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fixsliced AES-128 Multi-Block 32-Bit Register Packing Conservation) (`0/0/0`):** exact arithmetic audit (`0dacce6f4228a1b2`).
