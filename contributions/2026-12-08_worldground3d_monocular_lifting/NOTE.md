# WorldGround3D: Any-Prompt Monocular 3D Grounding in the Wild (`arXiv:2612.11709`)

- **Cycle:** `#2030` | **Contrib:** `#18541` | **Sweep:** `#20037`
- **Opportunity ID:** `OPP-2026-12-08-20067`
- **Domain:** `Monocular 3D Grounding & Projective Geometry (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_worldground3d_monocular_lifting.py`](./verify_worldground3d_monocular_lifting.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=5137146a5e52425798a3cd8e4ff1f06f88ae0f5ce72eb1f4ad55e7d4e56a8f17`
- **Lean 4.36.0 Module:** [`lean/Worldground3dMonocularLifting.lean`](./lean/Worldground3dMonocularLifting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact pinhole 3D back-projection lifting p = z K^{-1}[u,v,1]^T roundtrip, masked smooth-L1 lifting loss convexity, and GIoU matching bounds 1 - GIoU in [0, 2].

- Verified 10 exact-Q pinhole back-projection roundtrips, foreground-masked weighted smooth-L1 losses, and GIoU penalty bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including pinhole_roundtrip_num, giouPenalty_upper_bound, and lift_loss_monotone_weight (ALL_ZERO_BAD)
