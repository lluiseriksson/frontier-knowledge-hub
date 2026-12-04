# CaliPath: Causally Calibrated Shared and Routed Pathways for Continual Learning: Constructive Lean 4 Universal Shared-Pathway Parameter Efficiency proving sharing a backbone `pSh >= 1` across `T >= 2` continual tasks with per-task routed adapters `pRt` strictly uses fewer parameters than `T` independent full networks `pSh + T * pRt < T * (pSh + pRt)`

- **Original Paper:** QiHe Liu, Haoxiang Zhang, YongCheng Zhong, Fei Ye, Adrian G. Bors, JingLing Sun, Rongyao Hu, ShiJie Zhou, Jiguo Yu, [arXiv:2612.05589](https://arxiv.org/abs/2612.05589)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`427d6cad5fa95675`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_calipath_cl.py`](src/verify_calipath_cl.py), [`lean/CalipathCl.lean`](lean/CalipathCl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

QiHe Liu, Haoxiang Zhang, YongCheng Zhong, Fei Ye, Adrian G. Bors, JingLing Sun, Rongyao Hu, ShiJie Zhou, Jiguo Yu ([arXiv:2612.05589](https://arxiv.org/abs/2612.05589), *CaliPath: Causally Calibrated Shared and Routed Pathways for Continual Learning*) study CaliPath: Causally Calibrated Shared and Routed Pathways for Continual Learning.

## Our Verified Contribution

1. **Universal Shared-Pathway Parameter Efficiency proving sharing a backbone `pSh >= 1` across `T >= 2` continual tasks with per-task routed adapters `pRt` strictly uses fewer parameters than `T` independent full networks `pSh + T * pRt < T * (pSh + pRt)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CaliPath Shared-plus-Routed Continual-Learning Parameter Savings) (Python `0/0/0`, `427d6cad5fa95675`):** exact-Q/integer verification.
