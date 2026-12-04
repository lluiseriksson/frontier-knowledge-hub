# Compositional Symbolic Reasoning for Diffie--Hellman Group Operations: Constructive Lean 4 Universal Diffie-Hellman Shared-Secret Symmetry proving for every generator `g` and private exponents `a, b : Nat`, Alice's and Bob's key derivations coincide identically `(g ^ a) ^ b = (g ^ b) ^ a` and equal `g ^ (a * b)`

- **Original Paper:** Eloise Christian, Lyx Huston, Tejas Gadwalkar, Arthur Azevedo de Amorim, Edward V. Zieglar Jr, [arXiv:2612.06040](https://arxiv.org/abs/2612.06040)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ea076c84335bd4f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dh_symb_grp.py`](src/verify_dh_symb_grp.py), [`lean/DhSymbGrp.lean`](lean/DhSymbGrp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eloise Christian, Lyx Huston, Tejas Gadwalkar, Arthur Azevedo de Amorim, Edward V. Zieglar Jr ([arXiv:2612.06040](https://arxiv.org/abs/2612.06040), *Compositional Symbolic Reasoning for Diffie--Hellman Group Operations*) study Compositional Symbolic Reasoning for Diffie--Hellman Group Operations.

## Our Verified Contribution

1. **Universal Diffie-Hellman Shared-Secret Symmetry proving for every generator `g` and private exponents `a, b : Nat`, Alice's and Bob's key derivations coincide identically `(g ^ a) ^ b = (g ^ b) ^ a` and equal `g ^ (a * b)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diffie-Hellman Compositional Symbolic Exponent-Commutativity Law) (Python `0/0/0`, `6ea076c84335bd4f`):** exact-Q/integer verification.
