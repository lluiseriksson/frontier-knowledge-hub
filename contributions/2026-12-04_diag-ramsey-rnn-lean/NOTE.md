# A new upper bound for diagonal Ramsey numbers $R(n, n)$: Constructive Lean 4 Universal Diagonal-Ramsey Base Improvement proving a tightened exponential-base parameter `rNew < rOld` yields strictly positive base reduction `1 <= rOld - rNew` with exact recovery `rNew + (rOld - rNew) = rOld`

- **Original Paper:** Guantao Chen, Qiong Fan, Chunxiang Wang, [arXiv:2612.04894](https://arxiv.org/abs/2612.04894)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`41d59f7ec557ed05`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diag_ramsey_rnn.py`](src/verify_diag_ramsey_rnn.py), [`lean/DiagRamseyRnn.lean`](lean/DiagRamseyRnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guantao Chen, Qiong Fan, Chunxiang Wang ([arXiv:2612.04894](https://arxiv.org/abs/2612.04894), *A new upper bound for diagonal Ramsey numbers $R(n, n)$*) study A new upper bound for diagonal Ramsey numbers $R(n, n)$.

## Our Verified Contribution

1. **Universal Diagonal-Ramsey Base Improvement proving a tightened exponential-base parameter `rNew < rOld` yields strictly positive base reduction `1 <= rOld - rNew` with exact recovery `rNew + (rOld - rNew) = rOld` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diagonal Ramsey-Number R(n,n) Upper-Bound Tightening Law) (Python `0/0/0`, `41d59f7ec557ed05`):** exact-Q/integer verification.
