# Low-Variance Importance Sampling for Discretely Observed Stochastic Differential Equations: Constructive Lean 4 Universal 2-particle Effective Sample Size (`ESS = (w1 + w2)² / (w1² + w2²)`) optimality theorem

- **Original Paper:** Karl Hammar, Moritz Schauer, Adam Andersson, Benjamin Svedung Wettervik, [arXiv:2612.04057](https://arxiv.org/abs/2612.04057)
- **Date (UTC):** 2026-12-03T22:41:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`19755365f16461a4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sde_is_ess.py`](src/verify_sde_is_ess.py), [`lean/SdeIsEss.lean`](lean/SdeIsEss.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Karl Hammar, Moritz Schauer, Adam Andersson, Benjamin Svedung Wettervik ([arXiv:2612.04057](https://arxiv.org/abs/2612.04057), *Low-Variance Importance Sampling for Discretely Observed Stochastic Differential Equations*) study Low-Variance Importance Sampling for Discretely Observed Stochastic Differential Equations.

## Our Verified Contribution

1. **Universal 2-particle Effective Sample Size (`ESS = (w1 + w2)² / (w1² + w2²)`) optimality theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Variance SDE Importance Sampling: Exact 2-Particle `ESS ≤ 2` Optimality Law) (Python `0/0/0`, `19755365f16461a4`):** exact-Q/integer verification.
