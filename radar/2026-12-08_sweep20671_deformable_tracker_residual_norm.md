# Sweep #20671 — CEFFYL: Modelling Deformable Object Shape for Improved Point Tracking (`arXiv:2612.11240`, Cycle #2219)

- **Date:** 2026-12-08
- **Paper:** *CEFFYL: Modelling Deformable Object Shape for Improved Point Tracking*, `arXiv:2612.11240` (`Deformable Point Tracking & Bidirectional Attention (cs.CV)`)
- **Contribution:** [#18885 — `contributions/2026-12-08_deformable_tracker_residual_norm/NOTE.md`](../contributions/2026-12-08_deformable_tracker_residual_norm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20701` | **Verifier SHA-256:** `4059e83c7c09b00ad2a137ecf7481128168c288790ab71226ca758f9bca19416`
- **Verification:** **CLEAN PASS** — `python -W error verify_deformable_tracker_residual_norm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DeformableTrackerResidualNorm.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q deformable point-tracking frames confirming 4N^2 concatenated attention cost and nearest-neighbor distance bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including bidirPairs_quadruple, matchDistSq_shift, and matchDistSq_pos_x (ALL_ZERO_BAD)
