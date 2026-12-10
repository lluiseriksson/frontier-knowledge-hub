# AHa-3D: 3D-Based Feedback and Refinement Loop for Agentic Real2Sim (`arXiv:2612.15487`)

- **Cycle:** `#3360` | **Contrib:** `#25945` | **Sweep:** `#28931`
- **Opportunity ID:** `OPP-2026-12-10-28836`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV); Artificial Intelligence (cs.AI); Graphics (cs.GR)`
- **Python Verifier (`-W error`):** [`verify_aha3d_agentic_real2sim.py`](./verify_aha3d_agentic_real2sim.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cbe81993ed7ba89f9a6382c8cd27d0e0faab290200422ba553dc2a2b4f7105ca`
- **Lean 4.36.0 Module:** [`Aha3dAgenticReal2Sim.lean`](./Aha3dAgenticReal2Sim.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies triple IoU mask acceptance criteria (eq:mask_accept), X-Ray relative depth discrepancy flagging & priority score s(R) = 3/50 (eq:flag, eq:region_score), and additive rendering decomposition + photometric loss halving (eq:render, eq:delight).

- Verified 3 exact-Q Real2Sim agentic loop suites confirming triple IoU acceptance, depth discrepancy thresholding, and photometric loss reduction
- Formalized 20 Init-only Lean 4.36.0 theorems including mask_iou_gap_accepted, depth_flag_exceeds_abs, and region_score_capped (ALL_ZERO_BAD)
