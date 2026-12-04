# ReDexT: Training Diversity Improves Residual Policy Generalization for Dexterous Retargeting: Constructive Lean 4 Universal residual-policy decomposition proving refined joint command `aBase + aRes` uniquely isolates residual correction `(aBase + aRes) - aBase = aRes` and vanishes to base policy when `aRes = 0` on `Int`

- **Original Paper:** Jin-Chuan Shi, Yangjinhui Xu, Liyang Li, Muzhi Zhu, Jiadong Hong, Yue Hu, [arXiv:2612.02194](https://arxiv.org/abs/2612.02194)
- **Date (UTC):** 2026-12-04T09:44:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49fd73a0e4edca7d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_redext_dext_ret.py`](src/verify_redext_dext_ret.py), [`lean/RedextDextRet.lean`](lean/RedextDextRet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jin-Chuan Shi, Yangjinhui Xu, Liyang Li, Muzhi Zhu, Jiadong Hong, Yue Hu ([arXiv:2612.02194](https://arxiv.org/abs/2612.02194), *ReDexT: Training Diversity Improves Residual Policy Generalization for Dexterous Retargeting*) study ReDexT: Training Diversity Improves Residual Policy Generalization for Dexterous Retargeting.

## Our Verified Contribution

1. **Universal residual-policy decomposition proving refined joint command `aBase + aRes` uniquely isolates residual correction `(aBase + aRes) - aBase = aRes` and vanishes to base policy when `aRes = 0` on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReDexT Dexterous-Retargeting Base-Plus-Residual Action Identity) (Python `0/0/0`, `49fd73a0e4edca7d`):** exact-Q/integer verification.
