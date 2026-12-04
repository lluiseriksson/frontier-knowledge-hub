# Adiabatic Barometric Profiles from Isentropic Hydrostatic Equilibrium: Constructive Lean 4 Universal hydrostatic-balance monotonicity proving for positive gravitational weight density `rg >= 1` and altitude gain `z1 < z2`, linearized barometric pressure strictly decreases (`p0 - rg * z2 < p0 - rg * z1`)

- **Original Paper:** Rafael Grossi Rodrigues, Maikel Yusat Ballester Furones, Ilya L. Shapiro, Slava G. Turyshev, [arXiv:2612.02488](https://arxiv.org/abs/2612.02488)
- **Date (UTC):** 2026-12-04T04:50:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`85905ca96ed3d23f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adiab_barometric_iso.py`](src/verify_adiab_barometric_iso.py), [`lean/AdiabBarometricIso.lean`](lean/AdiabBarometricIso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rafael Grossi Rodrigues, Maikel Yusat Ballester Furones, Ilya L. Shapiro, Slava G. Turyshev ([arXiv:2612.02488](https://arxiv.org/abs/2612.02488), *Adiabatic Barometric Profiles from Isentropic Hydrostatic Equilibrium*) study Adiabatic Barometric Profiles from Isentropic Hydrostatic Equilibrium.

## Our Verified Contribution

1. **Universal hydrostatic-balance monotonicity proving for positive gravitational weight density `rg >= 1` and altitude gain `z1 < z2`, linearized barometric pressure strictly decreases (`p0 - rg * z2 < p0 - rg * z1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Isentropic Hydrostatic Barometric Pressure Altitude-Monotonicity Bound) (Python `0/0/0`, `85905ca96ed3d23f`):** exact-Q/integer verification.
