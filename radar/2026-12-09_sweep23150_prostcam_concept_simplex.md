# Sweep #23150 — ProstCam: Interpretable Prostate Cancer Detection in Micro-Ultrasound under Weak Concept Supervision (`arXiv:2612.10694`, Cycle #2474)

- **Date:** 2026-12-09
- **Paper:** *ProstCam: Interpretable Prostate Cancer Detection in Micro-Ultrasound under Weak Concept Supervision*, `arXiv:2612.10694` (`Interpretable Medical Vision Concept Supervision & Grad-CAM (cs.CV)`)
- **Contribution:** [#20979 — `contributions/2026-12-09_prostcam_concept_simplex/NOTE.md`](../contributions/2026-12-09_prostcam_concept_simplex/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22676` | **Verifier SHA-256:** `111d40ad372d9b5c435f12afaf91f9d2d6e024700d01aa1d210b112a40ca4a38`
- **Verification:** **CLEAN PASS** — `python -W error verify_prostcam_concept_simplex.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ProstcamConceptSimplex.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q two-bin kernel probability normalization, tri-loss unit-concept box, and Grad-CAM weight envelope checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gradcam_upper_envelope, gradcam_lower_envelope, and bin_ordinal_gap_exact (ALL_ZERO_BAD)
