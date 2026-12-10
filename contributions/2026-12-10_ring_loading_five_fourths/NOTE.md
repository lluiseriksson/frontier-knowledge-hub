# An Upper Bound of L* + (5/4)D for the Ring Loading Problem (`arXiv:2612.08877`)

- **Cycle:** `#3169` | **Contrib:** `#25424` | **Sweep:** `#28295`
- **Opportunity ID:** `OPP-2026-12-10-28200`
- **Domain:** `Discrete Mathematics (cs.DM)`
- **Python Verifier (`-W error`):** [`verify_ring_loading_five_fourths.py`](./verify_ring_loading_five_fourths.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5d8719e4e99e356093378147a073a76589eb7f23b0e35ff9e67c5d47cf5fe056`
- **Lean 4.36.0 Module:** [`RingLoadingFiveFourths.lean`](./RingLoadingFiveFourths.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Skutella pattern cut identity sum_{<i} z_j - sum_{>=i} z_j = 2*p(i-1) - (x + w) eq:cut-identity, lifted step bound |ztilde_b - ztilde_a| <= delta <= 1/2 eq:delta/eq:lifted-step-diff, and L* + (5/4)D rounding thm:main.

- Verified 3 exact-Q ring-loading suites confirming symbolic cut identity across patterns, 1/2 lifted step caps, and explicit 4-node L <= L* + (5/4)*D witness
- Formalized 20 Init-only Lean 4.36.0 theorems including cut_identity_three_terms, sheet_width_half_upper, and five_fourths_cleared_slack (ALL_ZERO_BAD)
