# When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise: Constructive Lean 4 Universal token-budget conservation proving natural reasoning length plus forced "Wait" extensions (`nOrig + nWait <= cap`) strictly caps extension tokens at `nWait <= cap - nOrig` and leaves exact residual slack

- **Original Paper:** Luis Leal, [arXiv:2612.02436](https://arxiv.org/abs/2612.02436)
- **Date (UTC):** 2026-12-04T09:44:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00818d22082f983a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_budget_force_wait.py`](src/verify_budget_force_wait.py), [`lean/BudgetForceWait.lean`](lean/BudgetForceWait.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luis Leal ([arXiv:2612.02436](https://arxiv.org/abs/2612.02436), *When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise*) study When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise.

## Our Verified Contribution

1. **Universal token-budget conservation proving natural reasoning length plus forced "Wait" extensions (`nOrig + nWait <= cap`) strictly caps extension tokens at `nWait <= cap - nOrig` and leaves exact residual slack (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Budget-Forcing Forced-Wait Extension Token-Cap Ceiling Law) (Python `0/0/0`, `00818d22082f983a`):** exact-Q/integer verification.
