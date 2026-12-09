# On the fixed-point problem in mean field games of control (`arXiv:2612.10524`)

- **Cycle:** `#2548` | **Contrib:** `#21438` | **Sweep:** `#23669`
- **Opportunity ID:** `OPP-2026-12-09-23574`
- **Domain:** `Mean Field Games of Control & Optimal Transport Fixed Points (math.OC, math.PR)`
- **Python Verifier (`-W error`):** [`verify_mfg_control_fixed_point.py`](./verify_mfg_control_fixed_point.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a22164a5ac7451e9ab56ce36ed4797c1552c2240d3c0e267e0961a1bae1c56e3`
- **Lean 4.36.0 Module:** [`lean/MfgControlFixedPoint.lean`](./lean/MfgControlFixedPoint.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parabolic diffusion volatility (sigma^2+sigma_0^2)/2 >= 0, quadratic Fenchel-Young tightness, and W_1 empirical metric symmetry.

- Verified 3 exact-Q diffusion volatility, quadratic Legendre-Fenchel duality, and Wasserstein symmetry checks
- Formalized 20 Init-only Lean 4.36.0 theorems including two_vol_coeff_nonneg, fenchel_gap_nonneg, and fenchel_gap_tight (ALL_ZERO_BAD)
