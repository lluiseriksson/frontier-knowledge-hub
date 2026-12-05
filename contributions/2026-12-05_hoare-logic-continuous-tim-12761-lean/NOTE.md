# A Hoare Logic for Continuous-Time Stochastic Processes: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Kei Imada, Justin Hsu, [arXiv:2611.12761](https://arxiv.org/abs/2611.12761)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e3dff6be291c267`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hoare_logic_continuous_tim_12761.py`](src/verify_hoare_logic_continuous_tim_12761.py), [`lean/HoareLogicContinuousTim12761.lean`](lean/HoareLogicContinuousTim12761.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kei Imada, Justin Hsu ([arXiv:2611.12761](https://arxiv.org/abs/2611.12761), *A Hoare Logic for Continuous-Time Stochastic Processes*) present results in cs.LO.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `3e3dff6be291c267`):** exact rational/integer verification.
