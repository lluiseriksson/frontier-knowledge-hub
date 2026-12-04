# Sweep #5360 — Generation of Cryptography Algorithms Using AI Agents: Constructive Lean 4 Universal Bit-Level Feistel Invertibility proving for any Boolean round function `f : Bool → Bool` and halves `l r : Bool`, encrypting `(l, r) -> (r, xor l (f r))` and decrypting `(r', l') -> (xor l' (f r'), r')` identically recovers `(l, r)` (zero axioms!) (`arXiv:2612.05468`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Ashish Kundu, Ramana Kompella ([arXiv:2612.05468](https://arxiv.org/abs/2612.05468))
- **Contribution:** `contributions/2026-12-04_ai-crypto-gen-lean` (#5196)
- **Verification:** Python `0/0/0` (`7b0c614afb069bf0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bit-Level Feistel Invertibility proving for any Boolean round function `f : Bool → Bool` and halves `l r : Bool`, encrypting `(l, r) -> (r, xor l (f r))` and decrypting `(r', l') -> (xor l' (f r'), r')` identically recovers `(l, r)` (zero axioms!) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AI-Agent Cryptographic Primitive Generation Feistel-Round Exact Involution) (`0/0/0`):** exact arithmetic audit (`7b0c614afb069bf0`).
