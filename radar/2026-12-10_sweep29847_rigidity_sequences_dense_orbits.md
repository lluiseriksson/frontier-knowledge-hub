# Sweep #29847 — Rigidity sequences with dense orbits (`arXiv:2612.15459`, Cycle #3386)

- **Date:** 2026-12-10
- **Paper:** *Rigidity sequences with dense orbits*, `arXiv:2612.15459` (`Dynamical Systems (math.DS)`)
- **Contribution:** [#26756 — `contributions/2026-12-10_rigidity_sequences_dense_orbits/NOTE.md`](../contributions/2026-12-10_rigidity_sequences_dense_orbits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29752` | **Verifier SHA-256:** `f8773e2c0c168abb2e830781cac197c7f2d6a3976fe80e99cf2e0bf4b07d9be9`
- **Verification:** **CLEAN PASS** — `python -W error verify_rigidity_sequences_dense_orbits.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RigiditySequencesDenseOrbits.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact ergodic-theory suites confirming Stepin mixing convexity bounds, cyclic simultaneous overlap/rigidity witnesses, and factor decoupling
- Formalized 20 Init-only Lean 4.36.0 theorems including stepin_mixing_lower, stepin_mixing_upper, and measure_intersection_bounded (ALL_ZERO_BAD)
