# Sweep #20640 — Motion Prior Conditioning for Visual Trajectory Forecasting (`arXiv:2612.11311`, Cycle #2188)

- **Date:** 2026-12-08
- **Paper:** *Motion Prior Conditioning for Visual Trajectory Forecasting*, `arXiv:2612.11311` (`Visual Trajectory Forecasting & Motion Priors (cs.CV, cs.AI, cs.LG)`)
- **Contribution:** [#18854 — `contributions/2026-12-08_motion_prior_clip_luma_weights/NOTE.md`](../contributions/2026-12-08_motion_prior_clip_luma_weights/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20670` | **Verifier SHA-256:** `8422a9c3c24e8f4b10d5847fa9cb6446cf006ee246ab61ff7122d4c63ebf7879`
- **Verification:** **CLEAN PASS** — `python -W error verify_motion_prior_clip_luma_weights.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MotionPriorClipLumaWeights.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Rec.601 rational luminance transforms and [0,1] clipped reliability weights
- Formalized 20 Init-only Lean 4.36.0 theorems including luma1000_uniform_gray, luma1000_le_max, and clipU_idem (ALL_ZERO_BAD)
