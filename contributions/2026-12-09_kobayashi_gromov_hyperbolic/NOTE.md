# Gromov hyperbolicity of the Kobayashi distance via uniform spaces (`arXiv:2612.10583`)

- **Cycle:** `#2528` | **Contrib:** `#21418` | **Sweep:** `#23649`
- **Opportunity ID:** `OPP-2026-12-09-23554`
- **Domain:** `Complex Geometry, Kobayashi Distance & Gromov Hyperbolicity (math.CV)`
- **Python Verifier (`-W error`):** [`verify_kobayashi_gromov_hyperbolic.py`](./verify_kobayashi_gromov_hyperbolic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b8b17346aff989214f2c6c64ef53e6b1e80bdb47d8ca7ece42c73c2423b58570`
- **Lean 4.36.0 Module:** [`lean/KobayashiGromovHyperbolic.lean`](./lean/KobayashiGromovHyperbolic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gromov product 4-point delta inequality, additive quasihyperbolic boundary bound, and squared AM-GM denominator dominance.

- Verified 3 exact-Q four-point Gromov product delta inequality, additive quasihyperbolic numerator bound, and boundary symmetry checks
- Formalized 20 Init-only Lean 4.36.0 theorems including uniform_am_gm_sq, hyper_delta_four_point, and qh_num_ge_max (ALL_ZERO_BAD)
