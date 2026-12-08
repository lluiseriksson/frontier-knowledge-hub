# Saliency-Conditioned Nonlinear Representation Learning for Infrared Small Target Detection (`arXiv:2612.11300`)

- **Cycle:** `#2193` | **Contrib:** `#18859` | **Sweep:** `#20645`
- **Opportunity ID:** `OPP-2026-12-08-20675`
- **Domain:** `Infrared Small Target Detection & Segmentation Metrics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_infrared_target_iou_f1_bounds.py`](./verify_infrared_target_iou_f1_bounds.py) — `CHECKS=4`, `OVERALL: ALL PASS`, `CERT_SHA256=4ca193f310bede1c56cfb13ee5dd4e92332a349fcdc6081dcd9dc236453ac4a6`
- **Lean 4.36.0 Module:** [`lean/InfraredTargetIouF1Bounds.lean`](./lean/InfraredTargetIouF1Bounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact segmentation dominance IoU <= F1 <= 1 and exact harmonic relation IoU (2 - F1) = F1.

- Verified 4 exact-Q confusion matrices checking F1-Precision-Recall collapse, harmonic conversion, and IoU <= F1 ordering
- Formalized 20 Init-only Lean 4.36.0 theorems including iou_le_f1_cross, iou_f1_harmonic_id, and unionCnt_ge_tp (ALL_ZERO_BAD)
