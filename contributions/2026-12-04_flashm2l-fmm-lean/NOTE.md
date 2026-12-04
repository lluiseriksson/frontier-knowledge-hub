# FlashM2L: A Parity-Ordered FP64 Tensor-Core Multipole-to-Local Operator That Runs the Black-Box FMM Above the FP64 Vector Peak: Constructive Lean 4 Universal Parity-Block Polarization Identity proving that reordering multipole-to-local interactions into even `(a + b)` and odd `(a - b)` parity blocks exactly diagonalizes the 2x2 Toeplitz kernel: `(a + b) * (x + y) + (a - b) * (x - y) = 2 * (a * x + b * y)`

- **Original Paper:** Dezhen Lu, Runguo Li, Zixiang Ni, Yuchen Tang, Jiaxing Yang, Jiarui Guo, [arXiv:2612.05388](https://arxiv.org/abs/2612.05388)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00e6036d80be3ff4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flashm2l_fmm.py`](src/verify_flashm2l_fmm.py), [`lean/Flashm2lFmm.lean`](lean/Flashm2lFmm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dezhen Lu, Runguo Li, Zixiang Ni, Yuchen Tang, Jiaxing Yang, Jiarui Guo ([arXiv:2612.05388](https://arxiv.org/abs/2612.05388), *FlashM2L: A Parity-Ordered FP64 Tensor-Core Multipole-to-Local Operator That Runs the Black-Box FMM Above the FP64 Vector Peak*) study FlashM2L: A Parity-Ordered FP64 Tensor-Core Multipole-to-Local Operator That Runs the Black-Box FMM Above the FP64 Vector Peak.

## Our Verified Contribution

1. **Universal Parity-Block Polarization Identity proving that reordering multipole-to-local interactions into even `(a + b)` and odd `(a - b)` parity blocks exactly diagonalizes the 2x2 Toeplitz kernel: `(a + b) * (x + y) + (a - b) * (x - y) = 2 * (a * x + b * y)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FlashM2L Parity-Ordered FMM Even-Odd Block-Diagonalization Identity) (Python `0/0/0`, `00e6036d80be3ff4`):** exact-Q/integer verification.
