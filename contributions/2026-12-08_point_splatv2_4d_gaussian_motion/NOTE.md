# PointSplatV2: Query-Based Feed-Forward 4D Gaussian Reconstruction (`arXiv:2612.11717`)

- **Cycle:** `#2039` | **Contrib:** `#18550` | **Sweep:** `#20046`
- **Opportunity ID:** `OPP-2026-12-08-20076`
- **Domain:** `4D Gaussian Splatting & Dynamic Reconstruction (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_point_splatv2_4d_gaussian_motion.py`](./verify_point_splatv2_4d_gaussian_motion.py) — `CHECKS=14`, `OVERALL: ALL PASS`, `CERT_SHA256=f451c1fa0dc8ffe94452340169da73e5ed6a9458abf5c0545a3f05178262a62a`
- **Lean 4.36.0 Module:** [`lean/PointSplatV2FourDGaussianMotion.lean`](./lean/PointSplatV2FourDGaussianMotion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear 4D Gaussian motion midpoint symmetry, velocity displacement invariance mu(t2) - mu(t1) = v*(t2-t1), and rational temporal opacity decay bounds.

- Verified 14 exact-Q linear trajectory symmetries, constant-velocity displacements, and rational temporal opacity decay envelopes
- Formalized 20 Init-only Lean 4.36.0 theorems including linearPos_at_anchor, linearPos_midpoint_sum, and linearPos_displacement (ALL_ZERO_BAD)
