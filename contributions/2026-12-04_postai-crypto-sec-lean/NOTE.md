# Post-AI Cryptography: Is Cryptographic Security Ready for AI-Driven Cryptanalysis?: Constructive Lean 4 Universal post-AI security criterion proving whenever nominal cipher bit-strength `bNom` exceeds minimum target `bMin` plus AI-cryptanalysis speedup `bDrop` (`bMin + bDrop <= bNom`), residual effective bit-security remains safe (`bMin <= bNom - bDrop`)

- **Original Paper:** Ali Mohammadi Ruzbahani, Abbas Yazdinejad, Hadis Karimipour, [arXiv:2612.00760](https://arxiv.org/abs/2612.00760)
- **Date (UTC):** 2026-12-04T12:05:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`acd3eee4c90f8608`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_postai_crypto_sec.py`](src/verify_postai_crypto_sec.py), [`lean/PostaiCryptoSec.lean`](lean/PostaiCryptoSec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Mohammadi Ruzbahani, Abbas Yazdinejad, Hadis Karimipour ([arXiv:2612.00760](https://arxiv.org/abs/2612.00760), *Post-AI Cryptography: Is Cryptographic Security Ready for AI-Driven Cryptanalysis?*) study Post-AI Cryptography: Is Cryptographic Security Ready for AI-Driven Cryptanalysis?.

## Our Verified Contribution

1. **Universal post-AI security criterion proving whenever nominal cipher bit-strength `bNom` exceeds minimum target `bMin` plus AI-cryptanalysis speedup `bDrop` (`bMin + bDrop <= bNom`), residual effective bit-security remains safe (`bMin <= bNom - bDrop`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Post-AI Cryptography Effective Bit-Security Margin Bound) (Python `0/0/0`, `acd3eee4c90f8608`):** exact-Q/integer verification.
