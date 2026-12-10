# R-Functions, Darboux Transformations, and the Universality of Spectral Surgery (`arXiv:2612.09056`)

- **Cycle:** `#3093` | **Contrib:** `#24983` | **Sweep:** `#27774`
- **Opportunity ID:** `OPP-2026-12-10-27679`
- **Domain:** `Spectral Theory & Analysis of PDEs (math.SP; math.AP)`
- **Python Verifier (`-W error`):** [`verify_herglotz_r_functions.py`](./verify_herglotz_r_functions.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8cffa71b80971196dc99a852d17b478c3feda9abea65932275e62314e99c89e7`
- **Lean 4.36.0 Module:** [`HerglotzRFunctions.lean`](./HerglotzRFunctions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete Herglotz representation Im R(z) > 0 thm:Herglotz-representation, Darboux/Krein inversion -1/R(z) upper half-plane invariance, and closed cone property R cap (-R) = R thm:R-cone.

- Verified 3 exact-Q rational spectral suites confirming Stieltjes atom Im R(x+iy) positivity, exact Cayley/Darboux -1/R(z) preservation, and convex cone linearity
- Formalized 20 Init-only Lean 4.36.0 theorems including cayley_transform_unit_disk, herglotz_intersection_real, and resolvent_denominator_pos (ALL_ZERO_BAD)
