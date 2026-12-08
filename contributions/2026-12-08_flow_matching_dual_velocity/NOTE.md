# SignFML: Gloss-Free Sign Language Production via Multi-Scale Latent Flow Matching (`arXiv:2612.11238`)

- **Cycle:** `#2224` | **Contrib:** `#18890` | **Sweep:** `#20676`
- **Opportunity ID:** `OPP-2026-12-08-20706`
- **Domain:** `Latent Flow Matching & Sign Language Production (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_flow_matching_dual_velocity.py`](./verify_flow_matching_dual_velocity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=07d4f06fb2f4b4192308655b27a7f38e2e005dbffd2b78ecd2f772582c408c58`
- **Lean 4.36.0 Module:** [`lean/FlowMatchingDualVelocity.lean`](./lean/FlowMatchingDualVelocity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies OT linear flow path equivalence (1 - t) z_0 + t z_1 = z_0 + t (z_1 - z_0), endpoint bounds, and dual velocity steering.

- Verified 3 exact-Q flow-matching trajectories confirming linear OT drift identity and zero-error prior velocity fixed points
- Formalized 20 Init-only Lean 4.36.0 theorems including otPath_eq_drift, otPath_ge_start, and otPath_le_end (ALL_ZERO_BAD)
