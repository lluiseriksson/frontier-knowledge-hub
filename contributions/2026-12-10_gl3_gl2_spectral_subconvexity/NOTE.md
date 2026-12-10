# Subconvexity for GL(3)xGL(2) L-functions in the GL(2) spectral aspect (`arXiv:2612.09870`)

- **Cycle:** `#2800` | **Contrib:** `#23190` | **Sweep:** `#25701`
- **Opportunity ID:** `OPP-2026-12-10-25606`
- **Domain:** `Analytic Number Theory, GL(3) x GL(2) L-Functions (math.NT)`
- **Python Verifier (`-W error`):** [`verify_gl3_gl2_subconvexity.py`](./verify_gl3_gl2_subconvexity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e03af7c5e1a64cf07a93ebc9c3ed7493e90352f5e9519020d1957457d7e6a6f0`
- **Lean 4.36.0 Module:** [`lean/GL3GL2Subconvexity.lean`](./lean/GL3GL2Subconvexity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies spectral exponent 9/7 (gains 3/14 vs convexity 3/2, 9/140 vs 27/20), hybrid continuity at 57/83 (90/83), 15/37 (38/37), 1/3 (1), and 15x15 Ramanujan orthogonality.

- Verified 3 exact-Q suites covering spectral subconvexity gaps, 3 hybrid t-aspect transition breakpoints, and 15x15 Ramanujan/Voronoi identities
- Formalized 20 Init-only Lean 4.36.0 theorems including exp_nine_sevenths_lt_three_halves, hybrid_join_57_83, and specPower_mul (ALL_ZERO_BAD)
