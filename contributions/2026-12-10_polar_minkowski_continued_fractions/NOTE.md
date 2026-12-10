# Polar--Minkowski Continued Fractions (`arXiv:2612.09650`)

- **Cycle:** `#2868` | **Contrib:** `#23633` | **Sweep:** `#26214`
- **Opportunity ID:** `OPP-2026-12-10-26119`
- **Domain:** `Metric & Convex Geometry, Polar-Minkowski Continued Fractions (math.MG)`
- **Python Verifier (`-W error`):** [`verify_polar_minkowski_cf.py`](./verify_polar_minkowski_cf.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=01ed1cd0fc3667138ea00329310a7e7cc6dc3df47b3c965c898c689f2eed1303`
- **Lean 4.36.0 Module:** [`PolarMinkowskiCF.lean`](./PolarMinkowskiCF.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact equality in one-step Thompson distortion contraction D/(1+c+c*D) = 1/7, rational quadratic fixed point a*=1/2 for c_L=9/4 (beta=1/4), and alternating convergents.

- Verified 3 exact-Q suites covering 1D Polar-Minkowski continued-fraction map a -> 1/(a+b), Thompson sharpness at 1/7, and rational fixed-point convergence
- Formalized 20 Init-only Lean 4.36.0 theorems including distortion_one_step_sharp_denom, cf_error_step_contract_half, and fixed_point_quadratic_expand (ALL_ZERO_BAD)
