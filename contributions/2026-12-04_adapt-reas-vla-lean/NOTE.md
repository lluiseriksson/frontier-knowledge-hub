# Think Less, Act Better: Adaptive Reasoning for Vision-Language-Action Models: Constructive Lean 4 Universal Adaptive-Reasoning Token Savings proving emitting `rAdp < rFull` reasoning tokens per step across `T >= 1` VLA control cycles strictly saves `T * (rFull - rAdp)` tokens (`T * rAdp < T * rFull`)

- **Original Paper:** Simon Sukup, Albert Wilcox, Giuliano Albanese, Carl Brander, Isar Meijer, Reuben Tan, Marc Pollefeys, Oier Mees, [arXiv:2612.05733](https://arxiv.org/abs/2612.05733)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4f38cc23df531b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adapt_reas_vla.py`](src/verify_adapt_reas_vla.py), [`lean/AdaptReasVla.lean`](lean/AdaptReasVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Simon Sukup, Albert Wilcox, Giuliano Albanese, Carl Brander, Isar Meijer, Reuben Tan, Marc Pollefeys, Oier Mees ([arXiv:2612.05733](https://arxiv.org/abs/2612.05733), *Think Less, Act Better: Adaptive Reasoning for Vision-Language-Action Models*) study Think Less, Act Better: Adaptive Reasoning for Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal Adaptive-Reasoning Token Savings proving emitting `rAdp < rFull` reasoning tokens per step across `T >= 1` VLA control cycles strictly saves `T * (rFull - rAdp)` tokens (`T * rAdp < T * rFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive-Reasoning VLA Thinking-Token Budget Reduction) (Python `0/0/0`, `b4f38cc23df531b9`):** exact-Q/integer verification.
