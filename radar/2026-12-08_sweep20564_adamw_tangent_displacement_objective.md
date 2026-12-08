# Sweep #20564 — Correcting AdamW Momentum with Feed-Forward Output Displacements (`arXiv:2612.11502`, Cycle #2112)

- **Date:** 2026-12-08
- **Paper:** *Correcting AdamW Momentum with Feed-Forward Output Displacements*, `arXiv:2612.11502` (`Optimizer Dynamics & FFN Tangent Displacements (cs.LG, cs.CL)`)
- **Contribution:** [#18778 — `contributions/2026-12-08_adamw_tangent_displacement_objective/NOTE.md`](../contributions/2026-12-08_adamw_tangent_displacement_objective/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20594` | **Verifier SHA-256:** `aab93348e70e532e0f8660667a2a6a1ebed9e6d5d50741b277ae25752c51a8b9`
- **Verification:** **CLEAN PASS** — `python -W error verify_adamw_tangent_displacement_objective.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AdamwTangentDisplacementObjective.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 7 exact-Q decoupled momentum mixing enclosures, finite-vs-tangent bilinear residuals, and ridge loss positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including momMix_lower, ffn_finite_minus_tan, and dispObj2_nonneg (ALL_ZERO_BAD)
