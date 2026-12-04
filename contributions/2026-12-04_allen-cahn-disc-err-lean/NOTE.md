# Optimal order error estimates of a full discretization to stochastic Allen-Cahn equation driven by fractional noise: Constructive Lean 4 Universal full-discretization refinement bound proving refining both spatial mesh error (`h1 < h2`) and time-step error (`k1 <= k2`) strictly tightens the additive space-time error envelope (`h1 + k1 < h2 + k2`)

- **Original Paper:** Minxing Zhang, Yongkui Zou, Shimin Chai, Qingguang Guan, [arXiv:2612.01346](https://arxiv.org/abs/2612.01346)
- **Date (UTC):** 2026-12-04T09:45:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d5729d79b4832fac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_allen_cahn_disc_err.py`](src/verify_allen_cahn_disc_err.py), [`lean/AllenCahnDiscErr.lean`](lean/AllenCahnDiscErr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minxing Zhang, Yongkui Zou, Shimin Chai, Qingguang Guan ([arXiv:2612.01346](https://arxiv.org/abs/2612.01346), *Optimal order error estimates of a full discretization to stochastic Allen-Cahn equation driven by fractional noise*) study Optimal order error estimates of a full discretization to stochastic Allen-Cahn equation driven by fractional noise.

## Our Verified Contribution

1. **Universal full-discretization refinement bound proving refining both spatial mesh error (`h1 < h2`) and time-step error (`k1 <= k2`) strictly tightens the additive space-time error envelope (`h1 + k1 < h2 + k2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stochastic Allen-Cahn Full Space-Time Discretization Error Monotonicity) (Python `0/0/0`, `d5729d79b4832fac`):** exact-Q/integer verification.
