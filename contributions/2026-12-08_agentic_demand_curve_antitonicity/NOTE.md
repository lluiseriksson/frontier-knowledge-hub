# Agentic Demand Curves: When Large Language Models Become Consumers (`arXiv:2612.11150`)

- **Cycle:** `#2269` | **Contrib:** `#19205` | **Sweep:** `#21166`
- **Opportunity ID:** `OPP-2026-12-08-21196`
- **Domain:** `LLM Economic Choice & Demand Antitonicity (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_agentic_demand_curve_antitonicity.py`](./verify_agentic_demand_curve_antitonicity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4d34d8612a5c89baff2af01c28d52040e83d45c992b3664606c74b1f07621437`
- **Lean 4.36.0 Module:** [`lean/AgenticDemandCurveAntitonicity.lean`](./lean/AgenticDemandCurveAntitonicity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies discrete LLM consumer Law of Demand sign (p2 - p1)*(q2 - q1) <= 0, discrete revenue decomposition, and telescoping revenue transitivity.

- Verified 3 exact-Q multi-price LLM agent demand schedules confirming Slutsky-signed antitonicity and revenue step identity
- Formalized 20 Init-only Lean 4.36.0 theorems including lawProd_nonpos, revGap_decomp, and revGap_trans (ALL_ZERO_BAD)
