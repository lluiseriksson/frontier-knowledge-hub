# 3DE-Agent: Toward Universal Instruction-Driven Agentic 3D Editing (`arXiv:2612.10959`)

- **Cycle:** `#2349` | **Contrib:** `#20085` | **Sweep:** `#22136`
- **Opportunity ID:** `OPP-2026-12-09-22166`
- **Domain:** `Instruction-Driven Agentic 3D Editing & OPSD Distillation (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_threede_opsd_distill.py`](./verify_threede_opsd_distill.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=888a8c2bf8f1168e8018faad7a8201b2e4b02fccd4439435c0559bf0de323b95`
- **Lean 4.36.0 Module:** [`lean/ThreeDeOpsdDistill.lean`](./lean/ThreeDeOpsdDistill.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3DE-Agent Gaussian-surrogate On-Policy Self-Distillation quadratic loss triangle inequality and midpoint off/on-policy schedule switch.

- Verified 3 exact-Q OPSD teacher-student discrepancy certificates confirming 2*(L(s,t)+L(t,g)) triangle enclosure and phase switch
- Formalized 20 Init-only Lean 4.36.0 theorems including opsdLoss_triangle, hybridStep_on_policy, and hybridStep_off_policy (ALL_ZERO_BAD)
