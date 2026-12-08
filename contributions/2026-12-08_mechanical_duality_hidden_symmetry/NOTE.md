# 3D Mechanical Structures with Duality-Induced Hidden Symmetry (`arXiv:2612.10938`)

- **Cycle:** `#1952` | **Contrib:** `#18463` | **Sweep:** `#19959`
- **Opportunity ID:** `OPP-2026-12-08-19989`
- **Domain:** `Soft Condensed Matter & Structural Mechanics (cond-mat.soft)`
- **Python Verifier (`-W error`):** [`verify_mechanical_duality_hidden_symmetry.py`](./verify_mechanical_duality_hidden_symmetry.py) — `CHECKS=32`, `OVERALL: ALL PASS`, `CERT_SHA256=67c1c1fc7fcea6658a85552f2a8997b8a3d5c0e983b9f904cb841a0caba89c6b`
- **Lean 4.36.0 Module:** [`lean/MechanicalDualityHiddenSymmetry.lean`](./lean/MechanicalDualityHiddenSymmetry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes self-dual dynamical matrix congruence D' = U^T D U, Maxwell-Calladine topological index N_0 - N_ss = d*N - N_bond, and hidden zero-mode spectral degeneracy in 3D metamaterials.

- Verified 32 exact-Q harmonic spring/hinge stiffness quadratic forms, rigid-translation null vectors, and self-dual congruence spectra
- Formalized 20 Init-only Lean 4.36.0 theorems including maxwell_rigid_motion_floor, maxwell_zero_vs_selfstress, and duality_rot_dot_invariant (ALL_ZERO_BAD)
