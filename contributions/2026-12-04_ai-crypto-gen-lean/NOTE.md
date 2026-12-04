# Generation of Cryptography Algorithms Using AI Agents: Constructive Lean 4 Universal Bit-Level Feistel Invertibility proving for any Boolean round function `f : Bool → Bool` and halves `l r : Bool`, encrypting `(l, r) -> (r, xor l (f r))` and decrypting `(r', l') -> (xor l' (f r'), r')` identically recovers `(l, r)` (zero axioms!)

- **Original Paper:** Ashish Kundu, Ramana Kompella, [arXiv:2612.05468](https://arxiv.org/abs/2612.05468)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7b0c614afb069bf0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ai_crypto_gen.py`](src/verify_ai_crypto_gen.py), [`lean/AiCryptoGen.lean`](lean/AiCryptoGen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ashish Kundu, Ramana Kompella ([arXiv:2612.05468](https://arxiv.org/abs/2612.05468), *Generation of Cryptography Algorithms Using AI Agents*) study Generation of Cryptography Algorithms Using AI Agents.

## Our Verified Contribution

1. **Universal Bit-Level Feistel Invertibility proving for any Boolean round function `f : Bool → Bool` and halves `l r : Bool`, encrypting `(l, r) -> (r, xor l (f r))` and decrypting `(r', l') -> (xor l' (f r'), r')` identically recovers `(l, r)` (zero axioms!) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AI-Agent Cryptographic Primitive Generation Feistel-Round Exact Involution) (Python `0/0/0`, `7b0c614afb069bf0`):** exact-Q/integer verification.
