# Sweep #21166 — Agentic Demand Curves: When Large Language Models Become Consumers (`arXiv:2612.11150`, Cycle #2269)

- **Date:** 2026-12-08
- **Paper:** *Agentic Demand Curves: When Large Language Models Become Consumers*, `arXiv:2612.11150` (`LLM Economic Choice & Demand Antitonicity (cs.AI)`)
- **Contribution:** [#19205 — `contributions/2026-12-08_agentic_demand_curve_antitonicity/NOTE.md`](../contributions/2026-12-08_agentic_demand_curve_antitonicity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21196` | **Verifier SHA-256:** `4d34d8612a5c89baff2af01c28d52040e83d45c992b3664606c74b1f07621437`
- **Verification:** **CLEAN PASS** — `python -W error verify_agentic_demand_curve_antitonicity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AgenticDemandCurveAntitonicity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-price LLM agent demand schedules confirming Slutsky-signed antitonicity and revenue step identity
- Formalized 20 Init-only Lean 4.36.0 theorems including lawProd_nonpos, revGap_decomp, and revGap_trans (ALL_ZERO_BAD)
