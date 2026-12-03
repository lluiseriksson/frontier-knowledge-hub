# Bayesian learning and data assimilation with differentiable glacier mass-balance models: Constructive Lean 4 Universal glacier accumulation-ablation mass-balance theorem (`b_t = acc_t - abl_t`)

- **Original Paper:** Pragay Shourya Moudgil, Kristoffer Aalstad, Regine Hock, [arXiv:2612.01539](https://arxiv.org/abs/2612.01539)
- **Date (UTC):** 2026-12-03T22:41:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dd62e178b58c2dbe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_glacier_mass_bal.py`](src/verify_glacier_mass_bal.py), [`lean/GlacierMassBal.lean`](lean/GlacierMassBal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pragay Shourya Moudgil, Kristoffer Aalstad, Regine Hock ([arXiv:2612.01539](https://arxiv.org/abs/2612.01539), *Bayesian learning and data assimilation with differentiable glacier mass-balance models*) study Bayesian learning and data assimilation with differentiable glacier mass-balance models.

## Our Verified Contribution

1. **Universal glacier accumulation-ablation mass-balance theorem (`b_t = acc_t - abl_t`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Differentiable Glacier Mass-Balance Models: Multi-Year Mass Conservation Law) (Python `0/0/0`, `dd62e178b58c2dbe`):** exact-Q/integer verification.
