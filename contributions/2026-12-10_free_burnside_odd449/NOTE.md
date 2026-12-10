# The Free Burnside Groups of Odd Exponent I. Exponents at Least 449: An Outline of the Proof (`arXiv:2612.09287`)

- **Cycle:** `#3019` | **Contrib:** `#24534` | **Sweep:** `#27255`
- **Opportunity ID:** `OPP-2026-12-10-27160`
- **Domain:** `Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_free_burnside_odd449.py`](./verify_free_burnside_odd449.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b96713f77186cd007a209560802a14d8e14f607d331f7e7543e7bb8b98749bbd`
- **Lean 4.36.0 Module:** [`FreeBurnsideOdd449.lean`](./FreeBurnsideOdd449.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies odd exponent threshold n = 2*k + 1 >= 449 (k >= 224) thm:main, Theorem C counting inequality J_1 - J_0 <= l_0 + l_1 + l_2 + 2 lem:count87, and 7-segment cover / middle-factor decomposition C = P M_3 Q' eq:cover / prop:719.

- Verified 3 exact combinatorial suites covering odd Burnside cyclic inverses, lem:count87 overlap bounds, and 7-part cover associativity
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_threshold_half_lb, count87_int_bound, and cover_seven_segment_assoc (ALL_ZERO_BAD)
