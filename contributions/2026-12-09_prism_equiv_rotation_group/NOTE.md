# PRISM: Prompt-Queried Rotation-Equivariant Representations for Outdoor Point Cloud Registration under Large Rotations (`arXiv:2612.11085`)

- **Cycle:** `#2294` | **Contrib:** `#19640` | **Sweep:** `#21636`
- **Opportunity ID:** `OPP-2026-12-09-21666`
- **Domain:** `Rotation-Equivariant Point Cloud Registration (cs.RO, cs.CV)`
- **Python Verifier (`-W error`):** [`verify_prism_equiv_rotation_group.py`](./verify_prism_equiv_rotation_group.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e486378d52ad60caf3f26c02d93210accfad9a238a3dbbc8046c19417be4fb5e`
- **Lean 4.36.0 Module:** [`lean/PrismEquivRotationGroup.lean`](./lean/PrismEquivRotationGroup.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies PRISM rotation-equivariant linear commutation W(R F) = R W(F), exact Euclidean norm preservation |R x|^2 = (c^2 + s^2)|x|^2, and exact inverse.

- Verified 3 exact-Q Pythagorean-triple SO(2) rotations confirming exact equivariance and norm invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including rotX_equiv_linear, rot_norm_identity, and rot_inverse_x (ALL_ZERO_BAD)
