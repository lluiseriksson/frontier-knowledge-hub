# Sharp stability for approximate phase isometries in real $L^p$ spaces (`arXiv:2612.08841`)

- **Cycle:** `#3186` | **Contrib:** `#25441` | **Sweep:** `#28312`
- **Opportunity ID:** `OPP-2026-12-10-28217`
- **Domain:** `Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_phase_isometry_lp_stability.py`](./verify_phase_isometry_lp_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=52ca4c9d54dc70c420d65d7bc23b448e7f7f2521bea8364d20776947bc202af0`
- **Lean 4.36.0 Module:** [`PhaseIsometryLpStability.lean`](./PhaseIsometryLpStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sorted-pair defect radial norm stability | ||f(x)|| - ||x|| | <= eps/2 cor:radial, Clarkson convexity exponent min(1/p, 1 - 1/p) eq:cpintro, and exact l_2 parallelogram modulus identity.

- Verified 3 exact-Q Banach/L^p phase-isometry suites confirming Delta_f(x,x) <= eps radial control and exact Clarkson/l_2 modulus identities
- Formalized 20 Init-only Lean 4.36.0 theorems including radial_half_epsilon_bound, l2_uniform_convexity_modulus, and holder_conjugate_exponents (ALL_ZERO_BAD)
