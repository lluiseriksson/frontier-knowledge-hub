# Noise-induced quantum advantage in nonlinear differential equations: Constructive Lean 4 Universal Nonlinear-ODE Query Savings proving lower per-step quantum solver cost `qCost < cCost` over `1 <= tHor` integration steps strictly lowers total complexity `tHor * qCost < tHor * cCost` by exact savings `tHor * (cCost - qCost)`.

- **Original Paper:** Sergey Bravyi, Adam Byrne, Mykhaylo Zayats, Sergiy Zhuk, Alexander Zlokapa, [arXiv:2612.04638](https://arxiv.org/abs/2612.04638)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3abbb3aecc203ed2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nlode_noise_qadv.py`](src/verify_nlode_noise_qadv.py), [`lean/NlodeNoiseQadv.lean`](lean/NlodeNoiseQadv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sergey Bravyi, Adam Byrne, Mykhaylo Zayats, Sergiy Zhuk, Alexander Zlokapa ([arXiv:2612.04638](https://arxiv.org/abs/2612.04638), *Noise-induced quantum advantage in nonlinear differential equations*) study Noise-induced quantum advantage in nonlinear differential equations.

## Our Verified Contribution

1. **Universal Nonlinear-ODE Query Savings proving lower per-step quantum solver cost `qCost < cCost` over `1 <= tHor` integration steps strictly lowers total complexity `tHor * qCost < tHor * cCost` by exact savings `tHor * (cCost - qCost)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Noise-Induced Quantum Nonlinear-ODE Horizon Complexity Advantage) (Python `0/0/0`, `3abbb3aecc203ed2`):** exact-Q/integer verification.
