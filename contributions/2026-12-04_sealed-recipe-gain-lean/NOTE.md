# A Sealed Benchmark for Forecasting Training-Recipe Gains at Small Scale: Constructive Lean 4 Universal small-scale forecasting rank stability proving if true recipe gain separation exceeds twice the forecast error bound (`gB + 2 * e < gA`), then worst-case perturbed small-scale scores still preserve strict recipe ordering (`gB + e < gA - e`)

- **Original Paper:** Shengwei Zhang, Shenkang Qian, Mo Shi, Haoda Dai, Yuheng Song, Boming Zhang, [arXiv:2612.01714](https://arxiv.org/abs/2612.01714)
- **Date (UTC):** 2026-12-04T09:44:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fe306a0b24bc332c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sealed_recipe_gain.py`](src/verify_sealed_recipe_gain.py), [`lean/SealedRecipeGain.lean`](lean/SealedRecipeGain.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shengwei Zhang, Shenkang Qian, Mo Shi, Haoda Dai, Yuheng Song, Boming Zhang ([arXiv:2612.01714](https://arxiv.org/abs/2612.01714), *A Sealed Benchmark for Forecasting Training-Recipe Gains at Small Scale*) study A Sealed Benchmark for Forecasting Training-Recipe Gains at Small Scale.

## Our Verified Contribution

1. **Universal small-scale forecasting rank stability proving if true recipe gain separation exceeds twice the forecast error bound (`gB + 2 * e < gA`), then worst-case perturbed small-scale scores still preserve strict recipe ordering (`gB + e < gA - e`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sealed Small-Scale Training-Recipe Gain Rank Stability) (Python `0/0/0`, `fe306a0b24bc332c`):** exact-Q/integer verification.
