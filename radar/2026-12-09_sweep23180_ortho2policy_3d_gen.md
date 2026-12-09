# Sweep #23180 — Ortho2Policy: Two-Step 3D Manipulation through Orthogonal Coarse-to-Fine Generation (`arXiv:2612.10646`, Cycle #2504)

- **Date:** 2026-12-09
- **Paper:** *Ortho2Policy: Two-Step 3D Manipulation through Orthogonal Coarse-to-Fine Generation*, `arXiv:2612.10646` (`3D Robot Manipulation & Orthogonal Coarse-to-Fine Generation (cs.RO)`)
- **Contribution:** [#21009 — `contributions/2026-12-09_ortho2policy_3d_gen/NOTE.md`](../contributions/2026-12-09_ortho2policy_3d_gen/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22706` | **Verifier SHA-256:** `0287fef65e5556e399a4d7c693b9ddadf76fa5a955805a0be1ae2f0e3d77434f`
- **Verification:** **CLEAN PASS** — `python -W error verify_ortho2policy_3d_gen.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Ortho2Policy3dGen.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q orthogonal Pythagorean norm split, orthogonal projector residual cancellation, and coarse-to-fine error monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sq_norm2_add_expand, ortho_pythagorean, and ortho_norm_ge_coarse (ALL_ZERO_BAD)
