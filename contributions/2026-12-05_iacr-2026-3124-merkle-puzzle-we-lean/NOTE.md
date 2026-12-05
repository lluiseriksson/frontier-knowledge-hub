# Witness Encryption from Merkle Puzzles (iacr:2026/3124, Guan-Yogev): Constructive Lean 4.36.0 Query-Gap Split

- **Original Source:** Ziyi Guan, Eylon Yogev, [iacr:2026/3124](https://eprint.iacr.org/2026/3124)
- **Date (UTC):** 2026-12-05T18:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f05b195af07705c1`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_merkle_puzzle_we.py`](src/verify_merkle_puzzle_we.py), [`lean/MerklePuzzleWe.lean`](lean/MerklePuzzleWe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Ziyi Guan and Eylon Yogev ([iacr:2026/3124](https://eprint.iacr.org/2026/3124), *Witness Encryption from Merkle Puzzles*) realize witness encryption with quadratic random-oracle security.

## Our Verified Contribution

1. **Universal Random-Oracle Quadratic Query-Gap Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Merkle Puzzle Encryption Separation Audit (Python `0/0/0`, `f05b195af07705c1`):** exact-Q/integer verification.
