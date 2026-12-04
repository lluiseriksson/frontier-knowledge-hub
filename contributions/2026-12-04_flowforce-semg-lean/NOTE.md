# FlowForce: Hand Contact Force Estimation from Surface Electromyography via Conditional Flow Matching: Constructive Lean 4 Universal Five-Finger Force Conservation proving thumb plus four-finger normal forces `f1 + f2 + f3 + f4 + f5 = fTot` bound thumb share `f1 <= fTot ∧ fTot - f1 = f2 + f3 + f4 + f5`

- **Original Paper:** Han Xu, Yu Zhu, [arXiv:2612.05279](https://arxiv.org/abs/2612.05279)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a3f50d8af9598da`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flowforce_semg.py`](src/verify_flowforce_semg.py), [`lean/FlowforceSemg.lean`](lean/FlowforceSemg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Han Xu, Yu Zhu ([arXiv:2612.05279](https://arxiv.org/abs/2612.05279), *FlowForce: Hand Contact Force Estimation from Surface Electromyography via Conditional Flow Matching*) study FlowForce: Hand Contact Force Estimation from Surface Electromyography via Conditional Flow Matching.

## Our Verified Contribution

1. **Universal Five-Finger Force Conservation proving thumb plus four-finger normal forces `f1 + f2 + f3 + f4 + f5 = fTot` bound thumb share `f1 <= fTot ∧ fTot - f1 = f2 + f3 + f4 + f5` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FlowForce sEMG Five-Finger Contact-Force Equilibrium Sum Conservation) (Python `0/0/0`, `6a3f50d8af9598da`):** exact-Q/integer verification.
