# CEFFYL: Modelling Deformable Object Shape for Improved Point Tracking (`arXiv:2612.11240`)

- **Cycle:** `#2219` | **Contrib:** `#18885` | **Sweep:** `#20671`
- **Opportunity ID:** `OPP-2026-12-08-20701`
- **Domain:** `Deformable Point Tracking & Bidirectional Attention (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_deformable_tracker_residual_norm.py`](./verify_deformable_tracker_residual_norm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4059e83c7c09b00ad2a137ecf7481128168c288790ab71226ca758f9bca19416`
- **Lean 4.36.0 Module:** [`lean/DeformableTrackerResidualNorm.lean`](./lean/DeformableTrackerResidualNorm.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bidirectional 2N query-target attention scaling (2N)^2 = 4N^2 and visible nearest-neighbor 2D Euclidean metric symmetry.

- Verified 3 exact-Q deformable point-tracking frames confirming 4N^2 concatenated attention cost and nearest-neighbor distance bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including bidirPairs_quadruple, matchDistSq_shift, and matchDistSq_pos_x (ALL_ZERO_BAD)
