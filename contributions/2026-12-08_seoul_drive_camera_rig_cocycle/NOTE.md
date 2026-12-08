# Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds (`arXiv:2612.11222`)

- **Cycle:** `#2233` | **Contrib:** `#18899` | **Sweep:** `#20685`
- **Opportunity ID:** `OPP-2026-12-08-20715`
- **Domain:** `Autonomous Driving World Simulation & Multi-Camera Rig Geometry (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_seoul_drive_camera_rig_cocycle.py`](./verify_seoul_drive_camera_rig_cocycle.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ffe1c95678d769fe4230f67d4241927c6ab9202407d08627da0ae0e4b9b83927`
- **Lean 4.36.0 Module:** [`lean/SeoulDriveCameraRigCocycle.lean`](./lean/SeoulDriveCameraRigCocycle.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies multi-camera world-to-ego transfer cocycle invariance, exact forward-backward roundtrip, and global gauge cancellation.

- Verified 3 exact-Q camera-rig temporal transfer chains confirming affine inverse cancellation and static-rig identity
- Formalized 20 Init-only Lean 4.36.0 theorems including rigTransfer_roundtrip, rigTransfer_static, and rigTransfer_gauge_shift (ALL_ZERO_BAD)
