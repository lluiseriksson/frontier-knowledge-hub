# Correcting AdamW Momentum with Feed-Forward Output Displacements (`arXiv:2612.11502`)

- **Cycle:** `#2112` | **Contrib:** `#18778` | **Sweep:** `#20564`
- **Opportunity ID:** `OPP-2026-12-08-20594`
- **Domain:** `Optimizer Dynamics & FFN Tangent Displacements (cs.LG, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_adamw_tangent_displacement_objective.py`](./verify_adamw_tangent_displacement_objective.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=aab93348e70e532e0f8660667a2a6a1ebed9e6d5d50741b277ae25752c51a8b9`
- **Lean 4.36.0 Module:** [`lean/AdamwTangentDisplacementObjective.lean`](./lean/AdamwTangentDisplacementObjective.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies decoupled AdamW momentum convex bounds, bilinear second-order tangent remainder dWd * (dWu * x), and nonnegative displacement loss J >= 0.

- Verified 7 exact-Q decoupled momentum mixing enclosures, finite-vs-tangent bilinear residuals, and ridge loss positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including momMix_lower, ffn_finite_minus_tan, and dispObj2_nonneg (ALL_ZERO_BAD)
