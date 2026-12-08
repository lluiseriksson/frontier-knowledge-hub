# Sweep #20046 — PointSplatV2: Query-Based Feed-Forward 4D Gaussian Reconstruction (`arXiv:2612.11717`, Cycle #2039)

- **Date:** 2026-12-08
- **Paper:** *PointSplatV2: Query-Based Feed-Forward 4D Gaussian Reconstruction*, `arXiv:2612.11717` (`4D Gaussian Splatting & Dynamic Reconstruction (cs.CV)`)
- **Contribution:** [#18550 — `contributions/2026-12-08_point_splatv2_4d_gaussian_motion/NOTE.md`](../contributions/2026-12-08_point_splatv2_4d_gaussian_motion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20076` | **Verifier SHA-256:** `f451c1fa0dc8ffe94452340169da73e5ed6a9458abf5c0545a3f05178262a62a`
- **Verification:** **CLEAN PASS** — `python -W error verify_point_splatv2_4d_gaussian_motion.py` -> `CHECKS=14`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PointSplatV2FourDGaussianMotion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 14 exact-Q linear trajectory symmetries, constant-velocity displacements, and rational temporal opacity decay envelopes
- Formalized 20 Init-only Lean 4.36.0 theorems including linearPos_at_anchor, linearPos_midpoint_sum, and linearPos_displacement (ALL_ZERO_BAD)
