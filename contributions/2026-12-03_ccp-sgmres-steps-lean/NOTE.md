# Numerical simulations of CCP-2D GEC with sGMRES: Constructive Lean 4 Universal multi-RF-cycle implicit-vs-explicit step-count theorem (`Ntot = Ncyc * Nper`)

- **Original Paper:** Zhenyu Zou, Haoran Guan, Kangxin Liu, Yufeng Wei, Yipei Chen et al., [arXiv:2612.03038](https://arxiv.org/abs/2612.03038)
- **Date (UTC):** 2026-12-03T22:41:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f16d49e14e420ac5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ccp_sgmres_steps.py`](src/verify_ccp_sgmres_steps.py), [`lean/CcpSgmresSteps.lean`](lean/CcpSgmresSteps.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenyu Zou, Haoran Guan, Kangxin Liu, Yufeng Wei, Yipei Chen et al. ([arXiv:2612.03038](https://arxiv.org/abs/2612.03038), *Numerical simulations of CCP-2D GEC with sGMRES*) study Numerical simulations of CCP-2D GEC with sGMRES.

## Our Verified Contribution

1. **Universal multi-RF-cycle implicit-vs-explicit step-count theorem (`Ntot = Ncyc * Nper`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Capacitively Coupled Plasma (`sGMRES`): Multi-Cycle RF Timestep Reduction) (Python `0/0/0`, `f16d49e14e420ac5`):** exact-Q/integer verification.
