# Hybrid constrained-transport entropy-flux-limiter scheme for general-relativistic magnetohydrodynamics: Constructive Lean 4 Universal 2D Stokes constrained-transport exactness proving updating cell-face magnetic fluxes from four corner electric-field EMFs `(eNE, eNW, eSE, eSW)` annihilates discrete divergence identically (`(eNE - eSE) - (eNW - eSW) + (eNW - eNE) - (eSW - eSE) = 0`) on `Int`

- **Original Paper:** Talha Tariq, Sebastiano Bernuzzi, William Cook, [arXiv:2612.00187](https://arxiv.org/abs/2612.00187)
- **Date (UTC):** 2026-12-04T07:17:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`109f60948a03e99b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grmhd_ct_entropy.py`](src/verify_grmhd_ct_entropy.py), [`lean/GrmhdCtEntropy.lean`](lean/GrmhdCtEntropy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Talha Tariq, Sebastiano Bernuzzi, William Cook ([arXiv:2612.00187](https://arxiv.org/abs/2612.00187), *Hybrid constrained-transport entropy-flux-limiter scheme for general-relativistic magnetohydrodynamics*) study Hybrid constrained-transport entropy-flux-limiter scheme for general-relativistic magnetohydrodynamics.

## Our Verified Contribution

1. **Universal 2D Stokes constrained-transport exactness proving updating cell-face magnetic fluxes from four corner electric-field EMFs `(eNE, eNW, eSE, eSW)` annihilates discrete divergence identically (`(eNE - eSE) - (eNW - eSW) + (eNW - eNE) - (eSW - eSE) = 0`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GRMHD Constrained-Transport Discrete Divergence-Free Curl-Identity) (Python `0/0/0`, `109f60948a03e99b`):** exact-Q/integer verification.
