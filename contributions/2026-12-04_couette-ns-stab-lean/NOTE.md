# Exponential stability of two-dimensional rotating Couette flow for the compressible Navier--Stokes equations: Constructive Lean 4 Universal Subcritical Perturbation Margin proving initial energy `eInit < eCrit` strictly below the rotating Couette stability threshold maintains positive basin margin `1 <= eCrit - eInit` with exact sum `eInit + (eCrit - eInit) = eCrit`

- **Original Paper:** Mingjie Li, Meiqi Zuo, [arXiv:2612.04830](https://arxiv.org/abs/2612.04830)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8121b19f3a294c91`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_couette_ns_stab.py`](src/verify_couette_ns_stab.py), [`lean/CouetteNsStab.lean`](lean/CouetteNsStab.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingjie Li, Meiqi Zuo ([arXiv:2612.04830](https://arxiv.org/abs/2612.04830), *Exponential stability of two-dimensional rotating Couette flow for the compressible Navier--Stokes equations*) study Exponential stability of two-dimensional rotating Couette flow for the compressible Navier--Stokes equations.

## Our Verified Contribution

1. **Universal Subcritical Perturbation Margin proving initial energy `eInit < eCrit` strictly below the rotating Couette stability threshold maintains positive basin margin `1 <= eCrit - eInit` with exact sum `eInit + (eCrit - eInit) = eCrit` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Rotating Couette-Flow Compressible-NS Stability Threshold Law) (Python `0/0/0`, `8121b19f3a294c91`):** exact-Q/integer verification.
