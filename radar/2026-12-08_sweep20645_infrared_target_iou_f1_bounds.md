# Sweep #20645 — Saliency-Conditioned Nonlinear Representation Learning for Infrared Small Target Detection (`arXiv:2612.11300`, Cycle #2193)

- **Date:** 2026-12-08
- **Paper:** *Saliency-Conditioned Nonlinear Representation Learning for Infrared Small Target Detection*, `arXiv:2612.11300` (`Infrared Small Target Detection & Segmentation Metrics (cs.CV)`)
- **Contribution:** [#18859 — `contributions/2026-12-08_infrared_target_iou_f1_bounds/NOTE.md`](../contributions/2026-12-08_infrared_target_iou_f1_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20675` | **Verifier SHA-256:** `4ca193f310bede1c56cfb13ee5dd4e92332a349fcdc6081dcd9dc236453ac4a6`
- **Verification:** **CLEAN PASS** — `python -W error verify_infrared_target_iou_f1_bounds.py` -> `CHECKS=4`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InfraredTargetIouF1Bounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 4 exact-Q confusion matrices checking F1-Precision-Recall collapse, harmonic conversion, and IoU <= F1 ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including iou_le_f1_cross, iou_f1_harmonic_id, and unionCnt_ge_tp (ALL_ZERO_BAD)
