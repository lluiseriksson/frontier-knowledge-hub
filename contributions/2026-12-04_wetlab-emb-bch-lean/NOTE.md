# Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures: Constructive Lean 4 Universal Wet-Lab Mass-Balance Conservation proving dispensing `k` plate wells of aliquot volume `v` from stock `V` (`k * v <= V`) conserves total reagent `k * v + (V - k * v) = V` and permits one extra well whenever `v <= V - k * v`

- **Original Paper:** Xing Gao, Jiantong Chen, Zihou Zhu, Yude Zou, Xinyu Li, Yifei Yao, Shuai Wang, Zhaoyang Lyu, Jiafei Cao, Jianming Ma, Guanbo Jiao, Yukai Wang, Jian Mao, Kaixu Chen, Xinyu Lian, Shengxin Zhang, Dong Wang, Dongzhan Zhou, Ning Gao, Haoxiang Ma, Ningyu Yan, Bin Zhao, Weinan Zhang, Chunhua Shen, [arXiv:2612.05836](https://arxiv.org/abs/2612.05836)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a6b6de942a3d1e81`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wetlab_emb_bch.py`](src/verify_wetlab_emb_bch.py), [`lean/WetlabEmbBch.lean`](lean/WetlabEmbBch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xing Gao, Jiantong Chen, Zihou Zhu, Yude Zou, Xinyu Li, Yifei Yao, Shuai Wang, Zhaoyang Lyu, Jiafei Cao, Jianming Ma, Guanbo Jiao, Yukai Wang, Jian Mao, Kaixu Chen, Xinyu Lian, Shengxin Zhang, Dong Wang, Dongzhan Zhou, Ning Gao, Haoxiang Ma, Ningyu Yan, Bin Zhao, Weinan Zhang, Chunhua Shen ([arXiv:2612.05836](https://arxiv.org/abs/2612.05836), *Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures*) study Beyond Motion Execution: Benchmarking Embodied Agents on Wet-Lab Operations and Procedures.

## Our Verified Contribution

1. **Universal Wet-Lab Mass-Balance Conservation proving dispensing `k` plate wells of aliquot volume `v` from stock `V` (`k * v <= V`) conserves total reagent `k * v + (V - k * v) = V` and permits one extra well whenever `v <= V - k * v` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Embodied Wet-Lab Reagent Aliquot-Dispensing Volume Conservation) (Python `0/0/0`, `a6b6de942a3d1e81`):** exact-Q/integer verification.
