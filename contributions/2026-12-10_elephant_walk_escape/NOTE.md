# Escape Times of the Elephant Random Walk: Moments, Critical Constant, and Density at the Origin (`arXiv:2612.09061`)

- **Cycle:** `#3091` | **Contrib:** `#24981` | **Sweep:** `#27772`
- **Opportunity ID:** `OPP-2026-12-10-27677`
- **Domain:** `Probability Theory (math.PR)`
- **Python Verifier (`-W error`):** [`verify_elephant_walk_escape.py`](./verify_elephant_walk_escape.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d59aa52a4a151a783c2b7038b44141b8041c93c39b86bc8aee27c970f0c70df8`
- **Lean 4.36.0 Module:** [`ElephantWalkEscape.lean`](./ElephantWalkEscape.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies reflection transition symmetry lem:symmetry, martingale normalization A_{m+1} = A_m*(1+a/m) and increment bound eq:incr, and moment-exponent crossing r'/a vs 2r'+1-2a.

- Verified 3 exact-Q elephant random walk suites across superdiffusive 1/2 < a < 1 confirming reflection law invariance, exact martingale drift cancellation, and cleared exponent crossing identity
- Formalized 20 Init-only Lean 4.36.0 theorems including moment_exponent_identity_cleared, increment_numerator_upper, and reflection_transition_symmetry (ALL_ZERO_BAD)
