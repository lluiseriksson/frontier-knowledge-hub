# Camera-Free Lane Determination and Carrier-Phase Lane Tracking on Smartphones: Constructive Lean 4 Universal carrier-phase cycle-ambiguity recovery proving total phase `phi = N * lam + frac` with fractional remainder `frac < lam` uniquely recovers integer cycle ambiguity `phi / lam = N` and fractional phase `phi % lam = frac`

- **Original Paper:** Zhaohui Yang, Baoyi Huang, [arXiv:2612.00987](https://arxiv.org/abs/2612.00987)
- **Date (UTC):** 2026-12-04T07:17:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`57a99cfe1698c429`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_carrier_phase_lane.py`](src/verify_carrier_phase_lane.py), [`lean/CarrierPhaseLane.lean`](lean/CarrierPhaseLane.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaohui Yang, Baoyi Huang ([arXiv:2612.00987](https://arxiv.org/abs/2612.00987), *Camera-Free Lane Determination and Carrier-Phase Lane Tracking on Smartphones*) study Camera-Free Lane Determination and Carrier-Phase Lane Tracking on Smartphones.

## Our Verified Contribution

1. **Universal carrier-phase cycle-ambiguity recovery proving total phase `phi = N * lam + frac` with fractional remainder `frac < lam` uniquely recovers integer cycle ambiguity `phi / lam = N` and fractional phase `phi % lam = frac` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Smartphone Carrier-Phase Integer-Ambiguity Exact Wavelength Decomposition) (Python `0/0/0`, `57a99cfe1698c429`):** exact-Q/integer verification.
