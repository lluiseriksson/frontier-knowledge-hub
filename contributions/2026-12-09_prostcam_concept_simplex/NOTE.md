# ProstCam: Interpretable Prostate Cancer Detection in Micro-Ultrasound under Weak Concept Supervision (`arXiv:2612.10694`)

- **Cycle:** `#2474` | **Contrib:** `#20979` | **Sweep:** `#23150`
- **Opportunity ID:** `OPP-2026-12-09-22676`
- **Domain:** `Interpretable Medical Vision Concept Supervision & Grad-CAM (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_prostcam_concept_simplex.py`](./verify_prostcam_concept_simplex.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=111d40ad372d9b5c435f12afaf91f9d2d6e024700d01aa1d210b112a40ca4a38`
- **Lean 4.36.0 Module:** [`lean/ProstcamConceptSimplex.lean`](./lean/ProstcamConceptSimplex.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2-bin ordinal kernel normalization q(k)+q(k+1)=1, additive tri-loss monotonicity, and bilinear Grad-CAM weight envelope bounds.

- Verified 3 exact-Q two-bin kernel probability normalization, tri-loss unit-concept box, and Grad-CAM weight envelope checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gradcam_upper_envelope, gradcam_lower_envelope, and bin_ordinal_gap_exact (ALL_ZERO_BAD)
