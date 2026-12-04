# Does Inference-Time Reasoning Really Improve Video Understanding?: Constructive Lean 4 Universal Gain-vs-Regression Criterion proving that inference-time chain-of-thought strictly improves baseline accuracy `base < base + gain - reg` if and only if recovered questions exceed overthinking regressions `reg < gain` (for `reg <= base + gain`)

- **Original Paper:** Zhuohao Yu, Yu Zhou, Zhecan Wang, Rui Sun, Kai-Wei Chang, Nanyun Peng, [arXiv:2612.04859](https://arxiv.org/abs/2612.04859)
- **Date (UTC):** 2026-12-04T18:59:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b84bbecfa8967e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_inf_reas_vid.py`](src/verify_inf_reas_vid.py), [`lean/InfReasVid.lean`](lean/InfReasVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhuohao Yu, Yu Zhou, Zhecan Wang, Rui Sun, Kai-Wei Chang, Nanyun Peng ([arXiv:2612.04859](https://arxiv.org/abs/2612.04859), *Does Inference-Time Reasoning Really Improve Video Understanding?*) study Does Inference-Time Reasoning Really Improve Video Understanding?.

## Our Verified Contribution

1. **Universal Gain-vs-Regression Criterion proving that inference-time chain-of-thought strictly improves baseline accuracy `base < base + gain - reg` if and only if recovered questions exceed overthinking regressions `reg < gain` (for `reg <= base + gain`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Inference-Time Video Reasoning Gain-vs-Regression Net-Delta Criterion) (Python `0/0/0`, `9b84bbecfa8967e9`):** exact-Q/integer verification.
