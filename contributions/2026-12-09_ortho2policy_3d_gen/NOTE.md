# Ortho2Policy: Two-Step 3D Manipulation through Orthogonal Coarse-to-Fine Generation (`arXiv:2612.10646`)

- **Cycle:** `#2504` | **Contrib:** `#21009` | **Sweep:** `#23180`
- **Opportunity ID:** `OPP-2026-12-09-22706`
- **Domain:** `3D Robot Manipulation & Orthogonal Coarse-to-Fine Generation (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_ortho2policy_3d_gen.py`](./verify_ortho2policy_3d_gen.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0287fef65e5556e399a4d7c693b9ddadf76fa5a955805a0be1ae2f0e3d77434f`
- **Lean 4.36.0 Module:** [`lean/Ortho2Policy3dGen.lean`](./lean/Ortho2Policy3dGen.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal coarse/fine Pythagorean decomposition ||c+r||^2 = ||c||^2 + ||r||^2, projector orthogonality <P_orth v, u> = 0, and residual monotonicity.

- Verified 3 exact-Q orthogonal Pythagorean norm split, orthogonal projector residual cancellation, and coarse-to-fine error monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sq_norm2_add_expand, ortho_pythagorean, and ortho_norm_ge_coarse (ALL_ZERO_BAD)
