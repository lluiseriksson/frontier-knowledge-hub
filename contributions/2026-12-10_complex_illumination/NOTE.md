# Counterexamples to the Complex Illumination Conjectures (`arXiv:2612.09159`)

- **Cycle:** `#3057` | **Contrib:** `#24572` | **Sweep:** `#27293`
- **Opportunity ID:** `OPP-2026-12-10-27198`
- **Domain:** `Metric Geometry (math.MG)`
- **Python Verifier (`-W error`):** [`verify_complex_illumination.py`](./verify_complex_illumination.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9ec6c70ba571f79d56976e7a6fed98f12a32bf866feef2eda058a91a5a5a3cc2`
- **Lean 4.36.0 Module:** [`ComplexIllumination.lean`](./ComplexIllumination.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ill*(K) = 9/2 and product family ill*(K x D^m) = (9/2)*2^m thm:main, arc-measure bound |E_0|+|E_1|+|E_2| <= 4*pi/3 eq:mass, and Z[omega] norm identities.

- Verified 3 exact-Q suites over Z[omega] and product illumination ratios confirming ill*(K) = 9/2, mu <= 2/9 arc bound, and product formula for m = 1..5
- Formalized 20 Init-only Lean 4.36.0 theorems including eisenstein_norm_identity, eisenstein_norm_nonneg, and product_ill_star_multiplicative (ALL_ZERO_BAD)
