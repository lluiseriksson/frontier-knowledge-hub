# Sweep #20624 — Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal (`arXiv:2612.11355`, Cycle #2172)

- **Date:** 2026-12-08
- **Paper:** *Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal*, `arXiv:2612.11355` (`Humanoid Locomotion & Optimal Control Bounds (cs.RO)`)
- **Contribution:** [#18838 — `contributions/2026-12-08_humanoid_morphology_cot_bounds/NOTE.md`](../contributions/2026-12-08_humanoid_morphology_cot_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20654` | **Verifier SHA-256:** `674c3dc09de3375aed1675c51cddf0a0f11b3a773e0f1458044f3eb1bfcb4a5c`
- **Verification:** **CLEAN PASS** — `python -W error verify_humanoid_morphology_cot_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HumanoidMorphologyCotBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multi-joint torque-velocity CoT profiles confirming nonnegativity and c_max clipping bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including rectPower_subadd, cotClip_idem, and footSepSlack_nonneg (ALL_ZERO_BAD)
