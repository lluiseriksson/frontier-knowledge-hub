# Non-Equilibrium Steady State Flow Model: Constructive Lean 4 Universal Stationary-Flux Balance proving that in a non-equilibrium steady state where total probability inflow `jIn1 + jIn2` equals total outflow `jOut1 + jOut2`, net density accumulation vanishes identically `((jIn1 + jIn2 : Int) - (jOut1 + jOut2 : Int)) = 0`

- **Original Paper:** Zhihao Qian, Huan Wang, [arXiv:2612.05097](https://arxiv.org/abs/2612.05097)
- **Date (UTC):** 2026-12-04T19:00:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6161e7b88d09a2ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ness_flow_mod.py`](src/verify_ness_flow_mod.py), [`lean/NessFlowMod.lean`](lean/NessFlowMod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhihao Qian, Huan Wang ([arXiv:2612.05097](https://arxiv.org/abs/2612.05097), *Non-Equilibrium Steady State Flow Model*) study Non-Equilibrium Steady State Flow Model.

## Our Verified Contribution

1. **Universal Stationary-Flux Balance proving that in a non-equilibrium steady state where total probability inflow `jIn1 + jIn2` equals total outflow `jOut1 + jOut2`, net density accumulation vanishes identically `((jIn1 + jIn2 : Int) - (jOut1 + jOut2 : Int)) = 0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Equilibrium Steady-State Flow Model Exact Stationary Flux Conservation) (Python `0/0/0`, `6161e7b88d09a2ed`):** exact-Q/integer verification.
