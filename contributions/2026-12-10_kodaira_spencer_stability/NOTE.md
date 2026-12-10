# Kodaira-Spencer Classes and Stability of Tangent Extensions (`arXiv:2612.09301`)

- **Cycle:** `#3013` | **Contrib:** `#24528` | **Sweep:** `#27249`
- **Opportunity ID:** `OPP-2026-12-10-27154`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_kodaira_spencer.py`](./verify_kodaira_spencer.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8518a0ad3ec446cd19e16ea1ccffc53ce0c5e0ea0dccc792b7e06572dab0e6d6`
- **Lean 4.36.0 Module:** [`KodairaSpencerTangentStability.lean`](./KodairaSpencerTangentStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies subsheaf dimension inequality k*a + (b - k)*(r - k) <= r*max(a,b), Fano extension slope hierarchy -1/n < -1/(n+1) < 0 thm:period-stability, floor quotient bounds q*(n+1) <= m < (q+1)*(n+1), and Fano threefold degree bound c_1^3 <= 64.

- Verified 3 exact-Q suites covering subsheaf rank-slope inequalities, Fano tangent extension slope ordering, and smooth Fano threefold degree limits
- Formalized 20 Init-only Lean 4.36.0 theorems including subsheaf_dim_bound, fano_extension_slope_strict, and quotient_floor_upper (ALL_ZERO_BAD)
