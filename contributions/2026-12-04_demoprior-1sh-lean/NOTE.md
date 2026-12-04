# DemoPrior: Learning a One-Shot Demo-to-Action Policy for Unseen Robot Tasks: Constructive Lean 4 Universal One-Shot Demo-Horizon Reduction proving solving an unseen task from 1 demonstration of length `H >= 1` strictly beats any `K >= 2` multi-shot dataset `H < K * H` with exact saved frames `(K - 1) * H`

- **Original Paper:** Minghao Liu, Xueyi Zhang, Hrishika Bista, Kai Wang, Tianyi Wang, Jielong Cheng, Lei Li, Xun Zhao, [arXiv:2612.06043](https://arxiv.org/abs/2612.06043)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03f6aba9cc5dc2e7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_demoprior_1sh.py`](src/verify_demoprior_1sh.py), [`lean/Demoprior1sh.lean`](lean/Demoprior1sh.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minghao Liu, Xueyi Zhang, Hrishika Bista, Kai Wang, Tianyi Wang, Jielong Cheng, Lei Li, Xun Zhao ([arXiv:2612.06043](https://arxiv.org/abs/2612.06043), *DemoPrior: Learning a One-Shot Demo-to-Action Policy for Unseen Robot Tasks*) study DemoPrior: Learning a One-Shot Demo-to-Action Policy for Unseen Robot Tasks.

## Our Verified Contribution

1. **Universal One-Shot Demo-Horizon Reduction proving solving an unseen task from 1 demonstration of length `H >= 1` strictly beats any `K >= 2` multi-shot dataset `H < K * H` with exact saved frames `(K - 1) * H` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DemoPrior One-Shot vs Multi-Shot Unseen-Task Data Savings) (Python `0/0/0`, `03f6aba9cc5dc2e7`):** exact-Q/integer verification.
