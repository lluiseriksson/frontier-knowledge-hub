# Sweep #20037 — WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild (`arXiv:2612.11709`, Cycle #2030)

- **Date:** 2026-12-08
- **Paper:** *WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild*, `arXiv:2612.11709` (`Monocular 3D Grounding & Projective Geometry (cs.CV)`)
- **Contribution:** [#18541 — `contributions/2026-12-08_worldground3d_monocular_lifting/NOTE.md`](../contributions/2026-12-08_worldground3d_monocular_lifting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20067` | **Verifier SHA-256:** `5137146a5e52425798a3cd8e4ff1f06f88ae0f5ce72eb1f4ad55e7d4e56a8f17`
- **Verification:** **CLEAN PASS** — `python -W error verify_worldground3d_monocular_lifting.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Worldground3dMonocularLifting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact-Q pinhole back-projection roundtrips, foreground-masked weighted smooth-L1 losses, and GIoU penalty bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pinhole_roundtrip_num, giouPenalty_upper_bound, and lift_loss_monotone_weight (ALL_ZERO_BAD)
