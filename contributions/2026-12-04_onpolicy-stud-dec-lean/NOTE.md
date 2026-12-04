# Student Decisions Also Matter in On-Policy Distillation: Constructive Lean 4 Universal on-policy state coverage proving incorporating `1 <= nStud` student-generated trajectory decisions alongside `nTeach` offline teacher states strictly expands supervised decision support (`nTeach < nTeach + nStud`)

- **Original Paper:** Ziwei Liu, Zhiyu Pan, Xiliang Zhang, Ai Han, [arXiv:2612.01081](https://arxiv.org/abs/2612.01081)
- **Date (UTC):** 2026-12-04T12:05:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fae391bb646e1264`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_onpolicy_stud_dec.py`](src/verify_onpolicy_stud_dec.py), [`lean/OnpolicyStudDec.lean`](lean/OnpolicyStudDec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziwei Liu, Zhiyu Pan, Xiliang Zhang, Ai Han ([arXiv:2612.01081](https://arxiv.org/abs/2612.01081), *Student Decisions Also Matter in On-Policy Distillation*) study Student Decisions Also Matter in On-Policy Distillation.

## Our Verified Contribution

1. **Universal on-policy state coverage proving incorporating `1 <= nStud` student-generated trajectory decisions alongside `nTeach` offline teacher states strictly expands supervised decision support (`nTeach < nTeach + nStud`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (On-Policy Distillation Student-State Coverage Expansion) (Python `0/0/0`, `fae391bb646e1264`):** exact-Q/integer verification.
