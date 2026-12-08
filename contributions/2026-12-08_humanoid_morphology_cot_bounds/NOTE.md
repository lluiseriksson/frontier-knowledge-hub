# Learning Natural Humanoid Locomotion across Morphologies: From Whole-Body Walking to Perceptive Stair Traversal (`arXiv:2612.11355`)

- **Cycle:** `#2172` | **Contrib:** `#18838` | **Sweep:** `#20624`
- **Opportunity ID:** `OPP-2026-12-08-20654`
- **Domain:** `Humanoid Locomotion & Optimal Control Bounds (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_humanoid_morphology_cot_bounds.py`](./verify_humanoid_morphology_cot_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=674c3dc09de3375aed1675c51cddf0a0f11b3a773e0f1458044f3eb1bfcb4a5c`
- **Lean 4.36.0 Module:** [`lean/HumanoidMorphologyCotBounds.lean`](./lean/HumanoidMorphologyCotBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rectified positive actuator mechanical work sum, subadditive power clipping, and bounded mechanical Cost of Transport CoT <= c_max.

- Verified 3 exact-Q multi-joint torque-velocity CoT profiles confirming nonnegativity and c_max clipping bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including rectPower_subadd, cotClip_idem, and footSepSlack_nonneg (ALL_ZERO_BAD)
