# Noema: Toward a Digital Visual Brain with One Promptable Model: Constructive Lean 4 Universal multi-task parameter-sharing dominance proving 1 shared backbone + `k` lightweight prompts (`pBack + k*pPrompt`) uses strictly fewer parameters than `k` dedicated models (`k*pBack`) whenever `k*pPrompt < (k - 1)*pBack`

- **Original Paper:** Yanchen Wang, Yunlong Xu, Josh Wilson, Ruohan Zhang, Joy Hsu, Ehsan Adeli, [arXiv:2612.01183](https://arxiv.org/abs/2612.01183)
- **Date (UTC):** 2026-12-04T02:34:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2ef808029c2b0a25`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_noema_brain_share.py`](src/verify_noema_brain_share.py), [`lean/NoemaBrainShare.lean`](lean/NoemaBrainShare.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yanchen Wang, Yunlong Xu, Josh Wilson, Ruohan Zhang, Joy Hsu, Ehsan Adeli ([arXiv:2612.01183](https://arxiv.org/abs/2612.01183), *Noema: Toward a Digital Visual Brain with One Promptable Model*) study Noema: Toward a Digital Visual Brain with One Promptable Model.

## Our Verified Contribution

1. **Universal multi-task parameter-sharing dominance proving 1 shared backbone + `k` lightweight prompts (`pBack + k*pPrompt`) uses strictly fewer parameters than `k` dedicated models (`k*pBack`) whenever `k*pPrompt < (k - 1)*pBack` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Noema Unified Promptable Digital Visual Brain Parameter-Sharing Savings) (Python `0/0/0`, `2ef808029c2b0a25`):** exact-Q/integer verification.
