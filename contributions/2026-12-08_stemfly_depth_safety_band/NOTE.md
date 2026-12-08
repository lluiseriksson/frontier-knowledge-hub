# STEMFly: Enhancing UAV Vision-Language Navigation via Sensor Grounding, Temporal Diversity and Episodic Memory (`arXiv:2612.11683`)

- **Cycle:** `#2098` | **Contrib:** `#18764` | **Sweep:** `#20550`
- **Opportunity ID:** `OPP-2026-12-08-20580`
- **Domain:** `UAV Sensor Grounding & Altitude Deadband Safety (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_stemfly_depth_safety_band.py`](./verify_stemfly_depth_safety_band.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=e9ca408423df66d4f3e4a5b9e847a0b32016ba4a936fc2ec7433f4a49a7c725a`
- **Lean 4.36.0 Module:** [`lean/StemflyDepthSafetyBand.lean`](./lean/StemflyDepthSafetyBand.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies depth safety ratio R_c in [0, 1] monotonicity wrt distance cutoff tau_dist and exact trichotomy over IMU altitude deadband [H_min, H_max].

- Verified 10 exact-Q pixel clearance fraction sweeps and exact 3-zone IMU altitude safety partitions
- Formalized 20 Init-only Lean 4.36.0 theorems including closeMask_mono_tau, imuGuidance_safe, and imuGuidance_descend (ALL_ZERO_BAD)
