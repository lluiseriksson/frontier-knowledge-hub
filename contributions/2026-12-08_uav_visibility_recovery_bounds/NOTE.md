# Peekaboo: Visibility-Adaptive World-Action Models for Occlusion-Robust UAV Tracking (`arXiv:2612.11224`)

- **Cycle:** `#2227` | **Contrib:** `#18893` | **Sweep:** `#20679`
- **Opportunity ID:** `OPP-2026-12-08-20709`
- **Domain:** `Occlusion-Robust UAV Tracking Metrics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_uav_visibility_recovery_bounds.py`](./verify_uav_visibility_recovery_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a6ea15fd1ec8dd9e92e2b3990327906f0307c680bcebfebdb7314592374f2669`
- **Lean 4.36.0 Module:** [`lean/UavVisibilityRecoveryBounds.lean`](./lean/UavVisibilityRecoveryBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies UAV episode visibility complement VR + Occ = 1 and relative drift hinge (d_k - d_0)_+ non-negativity and monotonicity.

- Verified 3 exact-Q occlusion-tracking episodes confirming VR in [0, 1], occlusion conservation, and drift hinge bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including occGap_two_conserved, driftHinge_shift, and driftHinge_mono_dk (ALL_ZERO_BAD)
