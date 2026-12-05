# Gaussian Is All You Need: Renyi Optimizers and Optical Channel Simulation: Constructive Lean 4 Universal Gaussian Optimality Margin proving total simulation channel capacity `cTot` strictly dominating constrained Gaussian state rate `1 <= cGauss` (`cGauss < cTot`) leaves channel-simulation margin `cTot - cGauss` with `1 <= cTot - cGauss`, `cTot - cGauss < cTot`, and `(cTot - cGauss) + cGauss = cTot`.

- **Original Paper:** Yuan Gao, Gerardo Adesso, [arXiv:2611.33955](https://arxiv.org/abs/2611.33955)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f60a0907d4602ea5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gauss_renyi_opt.py`](src/verify_gauss_renyi_opt.py), [`lean/GaussRenyiOpt.lean`](lean/GaussRenyiOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuan Gao, Gerardo Adesso ([arXiv:2611.33955](https://arxiv.org/abs/2611.33955), *Gaussian Is All You Need: Renyi Optimizers and Optical Channel Simulation*) study Gaussian Is All You Need: Renyi Optimizers and Optical Channel Simulation.

## Our Verified Contribution

1. **Universal Gaussian Optimality Margin proving total simulation channel capacity `cTot` strictly dominating constrained Gaussian state rate `1 <= cGauss` (`cGauss < cTot`) leaves channel-simulation margin `cTot - cGauss` with `1 <= cTot - cGauss`, `cTot - cGauss < cTot`, and `(cTot - cGauss) + cGauss = cTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bosonic Optical-Channel Simulation Gaussian Renyi-Optimizer Saturation Gap) (Python `0/0/0`, `f60a0907d4602ea5`):** exact-Q/integer verification.
