# Householder-Based Design of Multivariable Super-Twisting Algorithm (`arXiv:2612.10115`)

- **Cycle:** `#2690` | **Contrib:** `#22295` | **Sweep:** `#24701`
- **Opportunity ID:** `OPP-2026-12-09-24606`
- **Domain:** `Systems and Control, Multivariable Sliding Mode Control (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_householder_super_twisting.py`](./verify_householder_super_twisting.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=91a69fe04470b79290357065c68684302ec2b892ce665d48454f94129a5d227a`
- **Lean 4.36.0 Module:** [`lean/HouseholderSuperTwisting.lean`](./lean/HouseholderSuperTwisting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rational Householder reflection involution H_u^2 = I, polytopic plant convex hull containment, and super-twisting gain bounds.

- Verified 3 exact-Q Householder reflection symmetries/involutions (dims 2,3,4), convex-hull polytopic mixing, and STA gain c(sigma) > alpha
- Formalized 20 Init-only Lean 4.36.0 theorems including householder_involution_1d, sta_gain_sq_strict, and polytopic_between_vertices (ALL_ZERO_BAD)
