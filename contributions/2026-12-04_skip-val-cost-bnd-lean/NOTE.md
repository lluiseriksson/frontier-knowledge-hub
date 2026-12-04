# Can we skip validation? A cross-family, cost-aware study of generalization measures for model selection: Constructive Lean 4 Universal model-selection compute savings proving fitting once (`1 <= C`) and scoring a validation-free generalization measure strictly beats `2 <= K`-fold cross-validation (`C < K * C`)

- **Original Paper:** Nikolaos Nikolaou, [arXiv:2612.00586](https://arxiv.org/abs/2612.00586)
- **Date (UTC):** 2026-12-04T12:05:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c1d2c18a039365e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_skip_val_cost_bnd.py`](src/verify_skip_val_cost_bnd.py), [`lean/SkipValCostBnd.lean`](lean/SkipValCostBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikolaos Nikolaou ([arXiv:2612.00586](https://arxiv.org/abs/2612.00586), *Can we skip validation? A cross-family, cost-aware study of generalization measures for model selection*) study Can we skip validation? A cross-family, cost-aware study of generalization measures for model selection.

## Our Verified Contribution

1. **Universal model-selection compute savings proving fitting once (`1 <= C`) and scoring a validation-free generalization measure strictly beats `2 <= K`-fold cross-validation (`C < K * C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Validation-Free Generalization-Measure Model-Selection Cost Dominance) (Python `0/0/0`, `c1d2c18a039365e9`):** exact-Q/integer verification.
