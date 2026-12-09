# Sweep #21636 — PRISM: Prompt-Queried Rotation-Equivariant Representations for Outdoor Point Cloud Registration under Large Rotations (`arXiv:2612.11085`, Cycle #2294)

- **Date:** 2026-12-09
- **Paper:** *PRISM: Prompt-Queried Rotation-Equivariant Representations for Outdoor Point Cloud Registration under Large Rotations*, `arXiv:2612.11085` (`Rotation-Equivariant Point Cloud Registration (cs.RO, cs.CV)`)
- **Contribution:** [#19640 — `contributions/2026-12-09_prism_equiv_rotation_group/NOTE.md`](../contributions/2026-12-09_prism_equiv_rotation_group/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21666` | **Verifier SHA-256:** `e486378d52ad60caf3f26c02d93210accfad9a238a3dbbc8046c19417be4fb5e`
- **Verification:** **CLEAN PASS** — `python -W error verify_prism_equiv_rotation_group.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrismEquivRotationGroup.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Pythagorean-triple SO(2) rotations confirming exact equivariance and norm invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including rotX_equiv_linear, rot_norm_identity, and rot_inverse_x (ALL_ZERO_BAD)
