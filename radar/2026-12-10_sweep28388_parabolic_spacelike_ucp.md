# Sweep #28388 — Space-like strong unique continuation for fully nonlinear parabolic equations (`arXiv:2612.08587`, Cycle #3262)

- **Date:** 2026-12-10
- **Paper:** *Space-like strong unique continuation for fully nonlinear parabolic equations*, `arXiv:2612.08587` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25517 — `contributions/2026-12-10_parabolic_spacelike_ucp/NOTE.md`](../contributions/2026-12-10_parabolic_spacelike_ucp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28293` | **Verifier SHA-256:** `4c019938377ae35a4a6cd195bb40dc06507b0aebfea0c65f41eefcbc536c69ad`
- **Verification:** **CLEAN PASS** — `python -W error verify_parabolic_spacelike_ucp.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ParabolicSpacelikeUcp.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q unique-continuation suites confirming ellipticity-Lipschitz brackets, geometric polynomial vanishing decay to k=5, and quadratic coercivity
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipticity_sandwich_width, parabolic_metric_nonneg, and divergence_matrix_coercive (ALL_ZERO_BAD)
