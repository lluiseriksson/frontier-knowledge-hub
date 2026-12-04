# MedDM-Bench: Multimodal Evaluation of Decision Models in Medicine: Constructive Lean 4 Universal Clinical Confusion-Matrix Conservation proving correct decisions `tp + tn` plus diagnostic errors `fp + fn` exactly partition cohort size `n` (`(tp + tn) + (fp + fn) = n`) and `tp <= tp + fn`

- **Original Paper:** Yunhao Bai, Zhongwei Qiu, Guangyu Guo, Wenqi Zhong, Juntao Jiang, Qinji Yu, Tony C. W. Mok, Ling Zhang, Yan Wang, [arXiv:2612.05872](https://arxiv.org/abs/2612.05872)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`77dea6960510e11f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meddm_bench.py`](src/verify_meddm_bench.py), [`lean/MeddmBench.lean`](lean/MeddmBench.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yunhao Bai, Zhongwei Qiu, Guangyu Guo, Wenqi Zhong, Juntao Jiang, Qinji Yu, Tony C. W. Mok, Ling Zhang, Yan Wang ([arXiv:2612.05872](https://arxiv.org/abs/2612.05872), *MedDM-Bench: Multimodal Evaluation of Decision Models in Medicine*) study MedDM-Bench: Multimodal Evaluation of Decision Models in Medicine.

## Our Verified Contribution

1. **Universal Clinical Confusion-Matrix Conservation proving correct decisions `tp + tn` plus diagnostic errors `fp + fn` exactly partition cohort size `n` (`(tp + tn) + (fp + fn) = n`) and `tp <= tp + fn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MedDM-Bench Clinical Decision-Model Confusion-Matrix Conservation) (Python `0/0/0`, `77dea6960510e11f`):** exact-Q/integer verification.
