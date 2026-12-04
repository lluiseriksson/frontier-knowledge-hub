# Fewer Messages or Coarser Messages? An Equal-Bit Comparison Between Recurrent Modules: Constructive Lean 4 Universal Equal-Bit Inverse Tradeoff proving under matched communication budget `m1 * b1 = m2 * b2` with coarser precision `b1 < b2` and `1 <= m2`, finer messages strictly reduce message count `m2 < m1`

- **Original Paper:** Xuanyu Yang, Tong Guo, [arXiv:2612.05825](https://arxiv.org/abs/2612.05825)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b1f52a5d504297b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_equal_bit_rec.py`](src/verify_equal_bit_rec.py), [`lean/EqualBitRec.lean`](lean/EqualBitRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuanyu Yang, Tong Guo ([arXiv:2612.05825](https://arxiv.org/abs/2612.05825), *Fewer Messages or Coarser Messages? An Equal-Bit Comparison Between Recurrent Modules*) study Fewer Messages or Coarser Messages? An Equal-Bit Comparison Between Recurrent Modules.

## Our Verified Contribution

1. **Universal Equal-Bit Inverse Tradeoff proving under matched communication budget `m1 * b1 = m2 * b2` with coarser precision `b1 < b2` and `1 <= m2`, finer messages strictly reduce message count `m2 < m1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Equal-Bit Recurrent-Module Message-Count vs Bit-Width Tradeoff) (Python `0/0/0`, `6b1f52a5d504297b`):** exact-Q/integer verification.
