# Theory of Randomized Block Encoding: Constructive Lean 4 Universal block-encoding ancilla dominance proving reducing per-step ancilla width (`aRand < aDet`) strictly lowers cumulative ancilla-step footprint across `1 <= L` evolution steps (`L * aRand < L * aDet`)

- **Original Paper:** Shintaro Ae, Yuki Koizumi, Kento Tsubouchi, Nobuyuki Yoshioka, [arXiv:2612.00219](https://arxiv.org/abs/2612.00219)
- **Date (UTC):** 2026-12-04T07:17:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fbe4cb766bcb3d2f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rand_block_enc.py`](src/verify_rand_block_enc.py), [`lean/RandBlockEnc.lean`](lean/RandBlockEnc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shintaro Ae, Yuki Koizumi, Kento Tsubouchi, Nobuyuki Yoshioka ([arXiv:2612.00219](https://arxiv.org/abs/2612.00219), *Theory of Randomized Block Encoding*) study Theory of Randomized Block Encoding.

## Our Verified Contribution

1. **Universal block-encoding ancilla dominance proving reducing per-step ancilla width (`aRand < aDet`) strictly lowers cumulative ancilla-step footprint across `1 <= L` evolution steps (`L * aRand < L * aDet`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Randomized Block-Encoding Ancilla-Resource Savings Dominance) (Python `0/0/0`, `fbe4cb766bcb3d2f`):** exact-Q/integer verification.
