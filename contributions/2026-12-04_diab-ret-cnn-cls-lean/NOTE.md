# Automatic Detection and Classification of Diabetic Retinopathy Stages Using CNN: Constructive Lean 4 Universal Five-Stage Grading Partition proving healthy count `s0` plus four pathologic stages `s1..s4` summing to `tot` satisfy `s0 <= tot ∧ s1 + s2 + s3 + s4 = tot - s0`

- **Original Paper:** Ratul Ghosh, Kuntal Ghosh, Sanjit Maitra, [arXiv:2612.00338](https://arxiv.org/abs/2612.00338)
- **Date (UTC):** 2026-12-04T12:06:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7847275d024d628`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diab_ret_cnn_cls.py`](src/verify_diab_ret_cnn_cls.py), [`lean/DiabRetCnnCls.lean`](lean/DiabRetCnnCls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ratul Ghosh, Kuntal Ghosh, Sanjit Maitra ([arXiv:2612.00338](https://arxiv.org/abs/2612.00338), *Automatic Detection and Classification of Diabetic Retinopathy Stages Using CNN*) study Automatic Detection and Classification of Diabetic Retinopathy Stages Using CNN.

## Our Verified Contribution

1. **Universal Five-Stage Grading Partition proving healthy count `s0` plus four pathologic stages `s1..s4` summing to `tot` satisfy `s0 <= tot ∧ s1 + s2 + s3 + s4 = tot - s0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diabetic Retinopathy Five-Stage Grading Conservation) (Python `0/0/0`, `b7847275d024d628`):** exact-Q/integer verification.
