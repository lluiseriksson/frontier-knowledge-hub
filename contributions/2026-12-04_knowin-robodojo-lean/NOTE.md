# KnowinAgent-for-RoboDojo Technical Report: Constructive Lean 4 Universal robotic-benchmark conservation proving solved plus unsolved RoboDojo episodes (`nPass + nFail = nTasks`) bounds success numerator (`nPass <= nTasks`) and uniquely determines failure count (`nFail = nTasks - nPass`)

- **Original Paper:** Chunyang Zhang, Chenxu Wang, Yehang Zhang, Haojian Huang, Wenqian Li, Dan Qiao, [arXiv:2612.01893](https://arxiv.org/abs/2612.01893)
- **Date (UTC):** 2026-12-04T09:44:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1bded3b989d7a621`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_knowin_robodojo.py`](src/verify_knowin_robodojo.py), [`lean/KnowinRobodojo.lean`](lean/KnowinRobodojo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunyang Zhang, Chenxu Wang, Yehang Zhang, Haojian Huang, Wenqian Li, Dan Qiao ([arXiv:2612.01893](https://arxiv.org/abs/2612.01893), *KnowinAgent-for-RoboDojo Technical Report*) study KnowinAgent-for-RoboDojo Technical Report.

## Our Verified Contribution

1. **Universal robotic-benchmark conservation proving solved plus unsolved RoboDojo episodes (`nPass + nFail = nTasks`) bounds success numerator (`nPass <= nTasks`) and uniquely determines failure count (`nFail = nTasks - nPass`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KnowinAgent RoboDojo Multi-Task Evaluation Partition Conservation) (Python `0/0/0`, `1bded3b989d7a621`):** exact-Q/integer verification.
