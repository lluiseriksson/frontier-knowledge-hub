# Sweep #30894 — Typed Plans, Lightweight Judges: Rethinking Representation and Verification in Tool-Calling Agents (`arXiv:2612.17231`, Cycle #3543)

- **Date:** 2026-12-11
- **Paper:** *Typed Plans, Lightweight Judges: Rethinking Representation and Verification in Tool-Calling Agents*, `arXiv:2612.17231` (`Artificial Intelligence (cs.AI); Computer Vision and Pattern Recognition (cs.CV); Multiagent Systems (cs.MA)`)
- **Contribution:** [#27658 — `contributions/2026-12-11_typed_plans_lightweight_judges/NOTE.md`](../contributions/2026-12-11_typed_plans_lightweight_judges/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30354` | **Verifier SHA-256:** `d82775d7608819d8fad3b704509e9f7fd4931abd565801ecb923a94e1bf46c0a`
- **Verification:** **CLEAN PASS** — `python -W error verify_typed_plans_lightweight_judges.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TypedPlansLightweightJudges.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q agent-verification suites confirming BFCL 94.9%, 19.5x safety amplification, and selective 4B-vs-27B judge cost savings
- Formalized 20 Init-only Lean 4.36.0 theorems including exact_harm_ratio_39_halves, reviewer_call_reduction_19_halves, and probability_complement_safe_danger (ALL_ZERO_BAD)
