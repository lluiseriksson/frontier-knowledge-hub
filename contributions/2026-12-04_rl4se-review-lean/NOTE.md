# The State of RL4SE: A Task-Oriented Review of Research on Reinforcement Learning for Software Engineering: Constructive Lean 4 Universal Test-Suite Repair Conservation proving an RL4SE patch fixing `1 <= fix <= f0` failing unit tests strictly lifts passed tests `p0 < p0 + fix` while preserving total suite size `(p0 + fix) + (f0 - fix) = p0 + f0`

- **Original Paper:** Yujia Fan, Zhengdong Huang, Jieming Zheng, Xiangyu Yan, Sinan Wang, Jie Zhang, Yepang Liu, [arXiv:2612.05832](https://arxiv.org/abs/2612.05832)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`139c28aca2aa4351`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rl4se_review.py`](src/verify_rl4se_review.py), [`lean/Rl4seReview.lean`](lean/Rl4seReview.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yujia Fan, Zhengdong Huang, Jieming Zheng, Xiangyu Yan, Sinan Wang, Jie Zhang, Yepang Liu ([arXiv:2612.05832](https://arxiv.org/abs/2612.05832), *The State of RL4SE: A Task-Oriented Review of Research on Reinforcement Learning for Software Engineering*) study The State of RL4SE: A Task-Oriented Review of Research on Reinforcement Learning for Software Engineering.

## Our Verified Contribution

1. **Universal Test-Suite Repair Conservation proving an RL4SE patch fixing `1 <= fix <= f0` failing unit tests strictly lifts passed tests `p0 < p0 + fix` while preserving total suite size `(p0 + fix) + (f0 - fix) = p0 + f0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RL4SE Software-Engineering Test-Suite Pass Conservation) (Python `0/0/0`, `139c28aca2aa4351`):** exact-Q/integer verification.
