# Implicit Time Stepping for Higher Order Flux-Reconstruction Schemes: Constructive Lean 4 Universal Implicit-Horizon Advance proving larger implicit CFL step `dtExp < dtImp` marched for `1 <= S` steps strictly advances simulated time `S * dtExp < S * dtImp` by exact `S * (dtImp - dtExp)`

- **Original Paper:** Rishit B. Modi, Mark W. Lohry, Luigi Martinelli, Freddie D. Witherden, [arXiv:2612.04665](https://arxiv.org/abs/2612.04665)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a7b163a6d705886`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_imp_flux_recon.py`](src/verify_imp_flux_recon.py), [`lean/ImpFluxRecon.lean`](lean/ImpFluxRecon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rishit B. Modi, Mark W. Lohry, Luigi Martinelli, Freddie D. Witherden ([arXiv:2612.04665](https://arxiv.org/abs/2612.04665), *Implicit Time Stepping for Higher Order Flux-Reconstruction Schemes*) study Implicit Time Stepping for Higher Order Flux-Reconstruction Schemes.

## Our Verified Contribution

1. **Universal Implicit-Horizon Advance proving larger implicit CFL step `dtExp < dtImp` marched for `1 <= S` steps strictly advances simulated time `S * dtExp < S * dtImp` by exact `S * (dtImp - dtExp)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Higher-Order Flux-Reconstruction Implicit Time-Step Advantage) (Python `0/0/0`, `2a7b163a6d705886`):** exact-Q/integer verification.
