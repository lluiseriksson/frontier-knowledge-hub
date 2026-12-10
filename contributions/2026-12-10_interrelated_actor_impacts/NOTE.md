# Conceptualising a framework to analyse impacts influenced by interrelated social actors (`arXiv:2612.08533`)

- **Cycle:** `#3282` | **Contrib:** `#25867` | **Sweep:** `#28853`
- **Opportunity ID:** `OPP-2026-12-10-28758`
- **Domain:** `Social Networks / Computers & Society / Multiagent (cs.SI; cs.CY; cs.MA)`
- **Python Verifier (`-W error`):** [`verify_interrelated_actor_impacts.py`](./verify_interrelated_actor_impacts.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e06e16aaa8bcc0070a0a1ae454a8470b5e996784dafef831b52713fbd4208009`
- **Lean 4.36.0 Module:** [`InterrelatedActorImpacts.lean`](./InterrelatedActorImpacts.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies actor tie impact total T_i = 7 with unit normalized share sum (eq:1, eq:4, eq:6), temporal dynamic transition P_{ij}(t) = 3/4 in [0, 1] (eq:5), and exact Median/MAD dispersion CV_i = 2/5 (eq:mad).

- Verified 3 exact-Q multiagent social-impact suites confirming bilateral share conservation, temporal propagation reweighting 3/4, and robust MAD/Median dispersion 2/5
- Formalized 20 Init-only Lean 4.36.0 theorems including share_simplex_conservation, threshold_convex_balance, and impact_product_nonneg (ALL_ZERO_BAD)
