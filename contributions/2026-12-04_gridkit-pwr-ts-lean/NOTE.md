# GridKit: Practical Modeling of Large Power Systems for Adaptive Time Step Integration: Constructive Lean 4 Universal Adaptive-Step Solver Savings proving positive skipped stiff sub-steps `saved >= 1` under `nAdapt + saved = nFixed` enforces `nAdapt < nFixed`

- **Original Paper:** Luke Lowery, Bart Szymanowski, Jongoh Baek, Nicholson Koukpaizan, Kaleb Brunhoeber, Philip Fackler, Adam Birchfield, Slaven Peles, [arXiv:2612.04603](https://arxiv.org/abs/2612.04603)
- **Date (UTC):** 2026-12-04T18:58:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f76f710f47bdd3fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gridkit_pwr_ts.py`](src/verify_gridkit_pwr_ts.py), [`lean/GridkitPwrTs.lean`](lean/GridkitPwrTs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luke Lowery, Bart Szymanowski, Jongoh Baek, Nicholson Koukpaizan, Kaleb Brunhoeber, Philip Fackler, Adam Birchfield, Slaven Peles ([arXiv:2612.04603](https://arxiv.org/abs/2612.04603), *GridKit: Practical Modeling of Large Power Systems for Adaptive Time Step Integration*) study GridKit: Practical Modeling of Large Power Systems for Adaptive Time Step Integration.

## Our Verified Contribution

1. **Universal Adaptive-Step Solver Savings proving positive skipped stiff sub-steps `saved >= 1` under `nAdapt + saved = nFixed` enforces `nAdapt < nFixed` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GridKit Adaptive Time-Step Power-System Integration Step Savings) (Python `0/0/0`, `f76f710f47bdd3fd`):** exact-Q/integer verification.
