# CtrlCIR: Condition-Controlled Composed Image Retrieval: Constructive Lean 4 Universal specification-completeness equivalence proving that when `k + c <= A` visual attributes are explicitly labeled keep (`k`) or change (`c`), zero ambiguous attributes remain (`A - (k + c) = 0`) IFF `k + c = A`

- **Original Paper:** Junyeong Jang, Chaeyoung Shin, Sangho Byeon, Seongwon Lee, [arXiv:2612.03302](https://arxiv.org/abs/2612.03302)
- **Date (UTC):** 2026-12-04T04:51:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a0e591354c38336`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ctrlcir_keep_chg.py`](src/verify_ctrlcir_keep_chg.py), [`lean/CtrlcirKeepChg.lean`](lean/CtrlcirKeepChg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyeong Jang, Chaeyoung Shin, Sangho Byeon, Seongwon Lee ([arXiv:2612.03302](https://arxiv.org/abs/2612.03302), *CtrlCIR: Condition-Controlled Composed Image Retrieval*) study CtrlCIR: Condition-Controlled Composed Image Retrieval.

## Our Verified Contribution

1. **Universal specification-completeness equivalence proving that when `k + c <= A` visual attributes are explicitly labeled keep (`k`) or change (`c`), zero ambiguous attributes remain (`A - (k + c) = 0`) IFF `k + c = A` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CtrlCIR Condition-Controlled Composed-Image-Retrieval Keep-Change Partition) (Python `0/0/0`, `2a0e591354c38336`):** exact-Q/integer verification.
