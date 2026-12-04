# Sweep #5562 — MedDM-Bench: Multimodal Evaluation of Decision Models in Medicine: Constructive Lean 4 Universal Clinical Confusion-Matrix Conservation proving correct decisions `tp + tn` plus diagnostic errors `fp + fn` exactly partition cohort size `n` (`(tp + tn) + (fp + fn) = n`) and `tp <= tp + fn` (`arXiv:2612.05872`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yunhao Bai, Zhongwei Qiu, Guangyu Guo, Wenqi Zhong, Juntao Jiang, Qinji Yu, Tony C. W. Mok, Ling Zhang, Yan Wang ([arXiv:2612.05872](https://arxiv.org/abs/2612.05872))
- **Contribution:** `contributions/2026-12-04_meddm-bench-lean` (#5398)
- **Verification:** Python `0/0/0` (`77dea6960510e11f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Clinical Confusion-Matrix Conservation proving correct decisions `tp + tn` plus diagnostic errors `fp + fn` exactly partition cohort size `n` (`(tp + tn) + (fp + fn) = n`) and `tp <= tp + fn` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MedDM-Bench Clinical Decision-Model Confusion-Matrix Conservation) (`0/0/0`):** exact arithmetic audit (`77dea6960510e11f`).
