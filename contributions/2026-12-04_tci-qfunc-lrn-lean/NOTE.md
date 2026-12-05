# Learning quantum functions using tensor cross interpolation: Constructive Lean 4 Universal TCI Query Savings proving low-bond-dimension TCI function evaluations `1 <= qTci` strictly fewer than full dense grid evaluations `qFull` (`qTci < qFull`) saves `qFull - qTci` quantum-circuit queries with `1 ≤ qFull - qTci`, `qFull - qTci < qFull`, and `(qFull - qTci) + qTci = qFull`.

- **Original Paper:** Seongwook Shin, Ryan Sweke, Jens Eisert, [arXiv:2611.35116](https://arxiv.org/abs/2611.35116)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`091df16b6feaf6d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tci_qfunc_lrn.py`](src/verify_tci_qfunc_lrn.py), [`lean/TciQfuncLrn.lean`](lean/TciQfuncLrn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seongwook Shin, Ryan Sweke, Jens Eisert ([arXiv:2611.35116](https://arxiv.org/abs/2611.35116), *Learning quantum functions using tensor cross interpolation*) study Learning quantum functions using tensor cross interpolation.

## Our Verified Contribution

1. **Universal TCI Query Savings proving low-bond-dimension TCI function evaluations `1 <= qTci` strictly fewer than full dense grid evaluations `qFull` (`qTci < qFull`) saves `qFull - qTci` quantum-circuit queries with `1 ≤ qFull - qTci`, `qFull - qTci < qFull`, and `(qFull - qTci) + qTci = qFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tensor-Cross-Interpolation Quantum-Function Sample-Complexity Reduction Bound) (Python `0/0/0`, `091df16b6feaf6d0`):** exact-Q/integer verification.
