# Code Any Shape: Feedforward 3D Program Generation from a Single Image (`arXiv:2612.11712`)

- **Cycle:** `#2032` | **Contrib:** `#18543` | **Sweep:** `#20039`
- **Opportunity ID:** `OPP-2026-12-08-20069`
- **Domain:** `3D Program Synthesis & Chamfer Geometry (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_code_any_shape_chamfer_symmetry.py`](./verify_code_any_shape_chamfer_symmetry.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=bb07f0462a0beb95be5e09299fd34a34e3c8d0e575c9de4ac3253700567777bc`
- **Lean 4.36.0 Module:** [`lean/CodeAnyShapeChamferSymmetry.lean`](./lean/CodeAnyShapeChamferSymmetry.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies bidirectional Chamfer metric non-negativity, self-coincidence vanishing d(Q,Q)=0, exchange symmetry d(Q,Q*) = d(Q*,Q), and 3D shift invariance.

- Verified 10 exact-Q bidirectional Chamfer symmetries, translation invariances, and precision-completeness lower bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including ptDistSq_symm, chamferSum_ge_acc, and translation_invariance_coord (ALL_ZERO_BAD)
