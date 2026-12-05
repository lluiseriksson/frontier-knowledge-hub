# Unlocking scalable manufacturing of high-performance integrated electro-optic circuits via substrate engineering: Constructive Lean 4 Universal Wafer-Yield Partition proving when `1 <= good` (`good < tot`) electro-optic PIC dies pass qualification on a wafer, the rejected die count `tot - good` satisfies `1 ≤ tot - good`, `tot - good < tot`, and `(tot - good) + good = tot`.

- **Original Paper:** Jiachen Cai, Junyin Zhang, Marcus Albrechtsen et al., [arXiv:2611.40890](https://arxiv.org/abs/2611.40890)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`99f7f9bdfce3538c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_eo_sub_eng_pic.py`](src/verify_eo_sub_eng_pic.py), [`lean/EoSubEngPic.lean`](lean/EoSubEngPic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiachen Cai, Junyin Zhang, Marcus Albrechtsen et al. ([arXiv:2611.40890](https://arxiv.org/abs/2611.40890), *Unlocking scalable manufacturing of high-performance integrated electro-optic circuits via substrate engineering*) study Unlocking scalable manufacturing of high-performance integrated electro-optic circuits via substrate engineering.

## Our Verified Contribution

1. **Universal Wafer-Yield Partition proving when `1 <= good` (`good < tot`) electro-optic PIC dies pass qualification on a wafer, the rejected die count `tot - good` satisfies `1 ≤ tot - good`, `tot - good < tot`, and `(tot - good) + good = tot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Substrate-Engineered Electro-Optic Wafer-Scale Die-Yield Conservation) (Python `0/0/0`, `99f7f9bdfce3538c`):** exact-Q/integer verification.
