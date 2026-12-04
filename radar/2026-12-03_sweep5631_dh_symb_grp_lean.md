# Sweep #5631 — Compositional Symbolic Reasoning for Diffie--Hellman Group Operations: Constructive Lean 4 Universal Diffie-Hellman Shared-Secret Symmetry proving for every generator `g` and private exponents `a, b : Nat`, Alice's and Bob's key derivations coincide identically `(g ^ a) ^ b = (g ^ b) ^ a` and equal `g ^ (a * b)` (`arXiv:2612.06040`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Eloise Christian, Lyx Huston, Tejas Gadwalkar, Arthur Azevedo de Amorim, Edward V. Zieglar Jr ([arXiv:2612.06040](https://arxiv.org/abs/2612.06040))
- **Contribution:** `contributions/2026-12-04_dh-symb-grp-lean` (#5467)
- **Verification:** Python `0/0/0` (`6ea076c84335bd4f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Diffie-Hellman Shared-Secret Symmetry proving for every generator `g` and private exponents `a, b : Nat`, Alice's and Bob's key derivations coincide identically `(g ^ a) ^ b = (g ^ b) ^ a` and equal `g ^ (a * b)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Diffie-Hellman Compositional Symbolic Exponent-Commutativity Law) (`0/0/0`):** exact arithmetic audit (`6ea076c84335bd4f`).
