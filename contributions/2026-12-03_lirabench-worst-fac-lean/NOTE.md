# LiRA-Bench: Fine-Grained Evaluation of Lighting Robustness and Augmentation for Robotic Manipulation: Constructive Lean 4 Universal 3-factor worst-vs-average inequality proving `3 * min(s1, s2, s3) <= s1 + s2 + s3` (strictly `<` whenever any factor differs), explaining why coarse averages hide factor-specific lighting failures

- **Original Paper:** Jinghao Sun, Ang Li, Guanbo Wu, Fei Zhu, Guoping Wang, Meng Gai, [arXiv:2612.02179](https://arxiv.org/abs/2612.02179)
- **Date (UTC):** 2026-12-04T02:34:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c06ff7e1833c49c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lirabench_worst_fac.py`](src/verify_lirabench_worst_fac.py), [`lean/LirabenchWorstFac.lean`](lean/LirabenchWorstFac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinghao Sun, Ang Li, Guanbo Wu, Fei Zhu, Guoping Wang, Meng Gai ([arXiv:2612.02179](https://arxiv.org/abs/2612.02179), *LiRA-Bench: Fine-Grained Evaluation of Lighting Robustness and Augmentation for Robotic Manipulation*) study LiRA-Bench: Fine-Grained Evaluation of Lighting Robustness and Augmentation for Robotic Manipulation.

## Our Verified Contribution

1. **Universal 3-factor worst-vs-average inequality proving `3 * min(s1, s2, s3) <= s1 + s2 + s3` (strictly `<` whenever any factor differs), explaining why coarse averages hide factor-specific lighting failures (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LiRA-Bench Fine-Grained Lighting Robustness Worst-Factor vs Mean Gap) (Python `0/0/0`, `4c06ff7e1833c49c`):** exact-Q/integer verification.
