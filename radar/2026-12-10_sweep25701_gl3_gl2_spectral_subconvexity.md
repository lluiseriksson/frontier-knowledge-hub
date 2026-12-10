# Sweep #25701 — Subconvexity for GL(3)xGL(2) L-functions in the GL(2) spectral aspect (`arXiv:2612.09870`, Cycle #2800)

- **Date:** 2026-12-10
- **Paper:** *Subconvexity for GL(3)xGL(2) L-functions in the GL(2) spectral aspect*, `arXiv:2612.09870` (`Analytic Number Theory, GL(3) x GL(2) L-Functions (math.NT)`)
- **Contribution:** [#23190 — `contributions/2026-12-10_gl3_gl2_spectral_subconvexity/NOTE.md`](../contributions/2026-12-10_gl3_gl2_spectral_subconvexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25606` | **Verifier SHA-256:** `e03af7c5e1a64cf07a93ebc9c3ed7493e90352f5e9519020d1957457d7e6a6f0`
- **Verification:** **CLEAN PASS** — `python -W error verify_gl3_gl2_subconvexity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GL3GL2Subconvexity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering spectral subconvexity gaps, 3 hybrid t-aspect transition breakpoints, and 15x15 Ramanujan/Voronoi identities
- Formalized 20 Init-only Lean 4.36.0 theorems including exp_nine_sevenths_lt_three_halves, hybrid_join_57_83, and specPower_mul (ALL_ZERO_BAD)
