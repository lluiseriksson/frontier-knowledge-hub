# Sweep #20039 — Code Any Shape: Feedforward 3D Program Generation from a Single Image (`arXiv:2612.11712`, Cycle #2032)

- **Date:** 2026-12-08
- **Paper:** *Code Any Shape: Feedforward 3D Program Generation from a Single Image*, `arXiv:2612.11712` (`3D Program Synthesis & Chamfer Geometry (cs.CV)`)
- **Contribution:** [#18543 — `contributions/2026-12-08_code_any_shape_chamfer_symmetry/NOTE.md`](../contributions/2026-12-08_code_any_shape_chamfer_symmetry/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20069` | **Verifier SHA-256:** `bb07f0462a0beb95be5e09299fd34a34e3c8d0e575c9de4ac3253700567777bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_code_any_shape_chamfer_symmetry.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CodeAnyShapeChamferSymmetry.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 10 exact-Q bidirectional Chamfer symmetries, translation invariances, and precision-completeness lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ptDistSq_symm, chamferSum_ge_acc, and translation_invariance_coord (ALL_ZERO_BAD)
