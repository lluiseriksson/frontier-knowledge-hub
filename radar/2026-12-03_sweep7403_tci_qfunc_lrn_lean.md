# Sweep #7403 — Learning quantum functions using tensor cross interpolation: Constructive Lean 4 Universal TCI Query Savings proving low-bond-dimension TCI function evaluations `1 <= qTci` strictly fewer than full dense grid evaluations `qFull` (`qTci < qFull`) saves `qFull - qTci` quantum-circuit queries with `1 ≤ qFull - qTci`, `qFull - qTci < qFull`, and `(qFull - qTci) + qTci = qFull`. (`arXiv:2611.35116`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Seongwook Shin, Ryan Sweke, Jens Eisert ([arXiv:2611.35116](https://arxiv.org/abs/2611.35116))
- **Contribution:** `contributions/2026-12-04_tci-qfunc-lrn-lean` (#7141)
- **Verification:** Python `0/0/0` (`091df16b6feaf6d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal TCI Query Savings proving low-bond-dimension TCI function evaluations `1 <= qTci` strictly fewer than full dense grid evaluations `qFull` (`qTci < qFull`) saves `qFull - qTci` quantum-circuit queries with `1 ≤ qFull - qTci`, `qFull - qTci < qFull`, and `(qFull - qTci) + qTci = qFull`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Tensor-Cross-Interpolation Quantum-Function Sample-Complexity Reduction Bound) (`0/0/0`):** exact arithmetic audit (`091df16b6feaf6d0`).
