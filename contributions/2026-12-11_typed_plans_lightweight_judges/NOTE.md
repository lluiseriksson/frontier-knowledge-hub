# Typed Plans, Lightweight Judges: Rethinking Representation and Verification in Tool-Calling Agents (`arXiv:2612.17231`)

- **Cycle:** `#3543` | **Contrib:** `#27658` | **Sweep:** `#30894`
- **Opportunity ID:** `OPP-2026-12-11-30354`
- **Domain:** `Artificial Intelligence (cs.AI); Computer Vision and Pattern Recognition (cs.CV); Multiagent Systems (cs.MA)`
- **Python Verifier (`-W error`):** [`verify_typed_plans_lightweight_judges.py`](./verify_typed_plans_lightweight_judges.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d82775d7608819d8fad3b704509e9f7fd4931abd565801ecb923a94e1bf46c0a`
- **Lean 4.36.0 Module:** [`TypedPlansLightweightJudges.lean`](./TypedPlansLightweightJudges.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies typed-IR tool-calling agent & selective 4B-judge verification gains: 94.9% BFCL accuracy beating GPT-4o alone (89.7%), 19.5x harmful-call reduction (15.6% -> 0.8%), 9.5x fewer heavy reviewer calls, and 2.96x helpful/harm ratio.

- Verified 3 exact-Q agent-verification suites confirming BFCL 94.9%, 19.5x safety amplification, and selective 4B-vs-27B judge cost savings
- Formalized 20 Init-only Lean 4.36.0 theorems including exact_harm_ratio_39_halves, reviewer_call_reduction_19_halves, and probability_complement_safe_danger (ALL_ZERO_BAD)
