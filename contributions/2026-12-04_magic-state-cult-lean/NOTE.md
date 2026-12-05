# Efficient and Addressable Magic State Cultivation on High-Rate Codes: Constructive Lean 4 Universal Block-Code Overhead Conservation proving `1 <= b` high-rate `[[n, k]]` code blocks with `k < n` strictly keep logical qubits below physical count `b * k < b * n` with exact redundancy `b * (n - k)`

- **Original Paper:** Cheng-Cheng Yu, Zi-Han Chen, Ming-Cheng Chen, Chen Zhao, [arXiv:2612.05984](https://arxiv.org/abs/2612.05984)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`53c7badd40a194b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_magic_state_cult.py`](src/verify_magic_state_cult.py), [`lean/MagicStateCult.lean`](lean/MagicStateCult.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cheng-Cheng Yu, Zi-Han Chen, Ming-Cheng Chen, Chen Zhao ([arXiv:2612.05984](https://arxiv.org/abs/2612.05984), *Efficient and Addressable Magic State Cultivation on High-Rate Codes*) study Efficient and Addressable Magic State Cultivation on High-Rate Codes.

## Our Verified Contribution

1. **Universal Block-Code Overhead Conservation proving `1 <= b` high-rate `[[n, k]]` code blocks with `k < n` strictly keep logical qubits below physical count `b * k < b * n` with exact redundancy `b * (n - k)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Rate Code Magic-State Cultivation Physical-Qubit Accounting) (Python `0/0/0`, `53c7badd40a194b2`):** exact-Q/integer verification.
