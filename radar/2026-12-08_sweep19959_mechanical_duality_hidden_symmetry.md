# Sweep #19959 — 3D Mechanical Structures with Duality-Induced Hidden Symmetry (`arXiv:2612.10938`, Cycle #1952)

- **Date:** 2026-12-08
- **Paper:** *3D Mechanical Structures with Duality-Induced Hidden Symmetry*, `arXiv:2612.10938` (`Soft Condensed Matter & Structural Mechanics (cond-mat.soft)`)
- **Contribution:** [#18463 — `contributions/2026-12-08_mechanical_duality_hidden_symmetry/NOTE.md`](../contributions/2026-12-08_mechanical_duality_hidden_symmetry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19989` | **Verifier SHA-256:** `67c1c1fc7fcea6658a85552f2a8997b8a3d5c0e983b9f904cb841a0caba89c6b`
- **Verification:** **CLEAN PASS** — `python -W error verify_mechanical_duality_hidden_symmetry.py` -> `CHECKS=32`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MechanicalDualityHiddenSymmetry.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 32 exact-Q harmonic spring/hinge stiffness quadratic forms, rigid-translation null vectors, and self-dual congruence spectra
- Formalized 20 Init-only Lean 4.36.0 theorems including maxwell_rigid_motion_floor, maxwell_zero_vs_selfstress, and duality_rot_dot_invariant (ALL_ZERO_BAD)
