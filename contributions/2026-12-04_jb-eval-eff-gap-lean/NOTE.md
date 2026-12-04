# SoK: Understanding the Gap Between Jailbreak Evaluation Scores and Attack Effectiveness: Constructive Lean 4 Universal Jailbreak Evaluation-Inflation Identity proving positive judge false-positives `1 <= fp` strictly inflate reported jailbreak hits `tp < tp + fp` above truly effective exploits while keeping exact gap `(tp + fp) - tp = fp`

- **Original Paper:** Yuanwei Wu, Kanye Ye Wang, Yicheng Li, Nanjun Zhou, Yunlong Mao, Sheng Zhong, [arXiv:2612.05583](https://arxiv.org/abs/2612.05583)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`96ee933e1812dcfe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jb_eval_eff_gap.py`](src/verify_jb_eval_eff_gap.py), [`lean/JbEvalEffGap.lean`](lean/JbEvalEffGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuanwei Wu, Kanye Ye Wang, Yicheng Li, Nanjun Zhou, Yunlong Mao, Sheng Zhong ([arXiv:2612.05583](https://arxiv.org/abs/2612.05583), *SoK: Understanding the Gap Between Jailbreak Evaluation Scores and Attack Effectiveness*) study SoK: Understanding the Gap Between Jailbreak Evaluation Scores and Attack Effectiveness.

## Our Verified Contribution

1. **Universal Jailbreak Evaluation-Inflation Identity proving positive judge false-positives `1 <= fp` strictly inflate reported jailbreak hits `tp < tp + fp` above truly effective exploits while keeping exact gap `(tp + fp) - tp = fp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Jailbreak Evaluator-Score vs True Attack-Effectiveness Gap) (Python `0/0/0`, `96ee933e1812dcfe`):** exact-Q/integer verification.
