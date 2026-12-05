# Polarization Directions in Turbulence with Coincident Emission and Faraday Rotation: Constructive Lean 4 Universal Internal-Faraday Depolarization proving internal Faraday dispersion loss `1 <= dep` (`dep < p0`) attenuates intrinsic synchrotron polarization to `p0 - dep < p0` with `1 ≤ p0 - dep` and `(p0 - dep) + dep = p0`.

- **Original Paper:** Aliaksandr Melnichenka, Alex Lazarian, Dmitri Pogosyan, [arXiv:2611.37925](https://arxiv.org/abs/2611.37925)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ccfaf72e07d017a5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_turb_pol_far.py`](src/verify_turb_pol_far.py), [`lean/TurbPolFar.lean`](lean/TurbPolFar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aliaksandr Melnichenka, Alex Lazarian, Dmitri Pogosyan ([arXiv:2611.37925](https://arxiv.org/abs/2611.37925), *Polarization Directions in Turbulence with Coincident Emission and Faraday Rotation*) study Polarization Directions in Turbulence with Coincident Emission and Faraday Rotation.

## Our Verified Contribution

1. **Universal Internal-Faraday Depolarization proving internal Faraday dispersion loss `1 <= dep` (`dep < p0`) attenuates intrinsic synchrotron polarization to `p0 - dep < p0` with `1 ≤ p0 - dep` and `(p0 - dep) + dep = p0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coincident-Emission Turbulent Faraday-Depolarization Signal Attenuation Bound) (Python `0/0/0`, `ccfaf72e07d017a5`):** exact-Q/integer verification.
