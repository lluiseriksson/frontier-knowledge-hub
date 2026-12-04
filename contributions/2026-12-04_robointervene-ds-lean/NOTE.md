# RoboIntervene: A Dataset for Learning When to Step In and How to Recover Robot Policy Execution: Constructive Lean 4 Universal Policy-Autonomy Conservation proving reducing human intervention steps `i2 <= i1` across fixed-length trajectories `a1 + i1 = T` and `a2 + i2 = T` monotonically increases autonomous execution `a1 <= a2`

- **Original Paper:** Cixiao Zhang, Jingwei Xu, Mufan Liu, Runhao Li, Yanhao Liu, Xiangyu Xu, Yehan Zhao, Zhenbo Yu, Yin Xu, [arXiv:2612.05133](https://arxiv.org/abs/2612.05133)
- **Date (UTC):** 2026-12-04T19:00:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73c9e295f3237644`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_robointervene_ds.py`](src/verify_robointervene_ds.py), [`lean/RobointerveneDs.lean`](lean/RobointerveneDs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cixiao Zhang, Jingwei Xu, Mufan Liu, Runhao Li, Yanhao Liu, Xiangyu Xu, Yehan Zhao, Zhenbo Yu, Yin Xu ([arXiv:2612.05133](https://arxiv.org/abs/2612.05133), *RoboIntervene: A Dataset for Learning When to Step In and How to Recover Robot Policy Execution*) study RoboIntervene: A Dataset for Learning When to Step In and How to Recover Robot Policy Execution.

## Our Verified Contribution

1. **Universal Policy-Autonomy Conservation proving reducing human intervention steps `i2 <= i1` across fixed-length trajectories `a1 + i1 = T` and `a2 + i2 = T` monotonically increases autonomous execution `a1 <= a2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RoboIntervene Autonomous-vs-Human-Intervention Episode Conservation) (Python `0/0/0`, `73c9e295f3237644`):** exact-Q/integer verification.
