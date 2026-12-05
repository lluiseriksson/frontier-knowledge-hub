# Numerical Range of Semilinear Quaternionic Operators: Constructive Lean 4 Universal Numerical-Radius Dominance proving numerical radius `wNum <= nOp` obeys `wNum + (nOp - wNum) = nOp`, becoming radial (`wNum = nOp`) iff norm excess vanishes (`nOp - wNum = 0`)

- **Original Paper:** Santhosh Kumar Pamula, Kuldeep K. Patel, [arXiv:2612.05787](https://arxiv.org/abs/2612.05787)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38d8eb65e1849e2c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quat_semilin_nr.py`](src/verify_quat_semilin_nr.py), [`lean/QuatSemilinNr.lean`](lean/QuatSemilinNr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Santhosh Kumar Pamula, Kuldeep K. Patel ([arXiv:2612.05787](https://arxiv.org/abs/2612.05787), *Numerical Range of Semilinear Quaternionic Operators*) study Numerical Range of Semilinear Quaternionic Operators.

## Our Verified Contribution

1. **Universal Numerical-Radius Dominance proving numerical radius `wNum <= nOp` obeys `wNum + (nOp - wNum) = nOp`, becoming radial (`wNum = nOp`) iff norm excess vanishes (`nOp - wNum = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Semilinear Quaternionic-Operator Numerical-Radius Bound) (Python `0/0/0`, `38d8eb65e1849e2c`):** exact-Q/integer verification.
