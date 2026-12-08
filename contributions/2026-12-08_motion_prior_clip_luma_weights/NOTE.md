# Motion Prior Conditioning for Visual Trajectory Forecasting (`arXiv:2612.11311`)

- **Cycle:** `#2188` | **Contrib:** `#18854` | **Sweep:** `#20640`
- **Opportunity ID:** `OPP-2026-12-08-20670`
- **Domain:** `Visual Trajectory Forecasting & Motion Priors (cs.CV, cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_motion_prior_clip_luma_weights.py`](./verify_motion_prior_clip_luma_weights.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8422a9c3c24e8f4b10d5847fa9cb6446cf006ee246ab61ff7122d4c63ebf7879`
- **Lean 4.36.0 Module:** [`lean/MotionPriorClipLumaWeights.lean`](./lean/MotionPriorClipLumaWeights.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Rec.601 luminance coefficient simplex 299 + 587 + 114 = 1000, gray preservation, and idempotent motion weight clipping.

- Verified 3 exact-Q Rec.601 rational luminance transforms and [0,1] clipped reliability weights
- Formalized 20 Init-only Lean 4.36.0 theorems including luma1000_uniform_gray, luma1000_le_max, and clipU_idem (ALL_ZERO_BAD)
