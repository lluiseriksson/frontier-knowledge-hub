# Sweep #25217 — On total mean curvature and Morse index for one-phase free boundaries (`arXiv:2612.09947`, Cycle #2761)

- **Date:** 2026-12-09
- **Paper:** *On total mean curvature and Morse index for one-phase free boundaries*, `arXiv:2612.09947` (`Analysis of PDEs & Differential Geometry, Free-Boundary Morse Index (math.AP, math.DG)`)
- **Contribution:** [#22781 — `contributions/2026-12-09_one_phase_free_boundary_morse_index/NOTE.md`](../contributions/2026-12-09_one_phase_free_boundary_morse_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25122` | **Verifier SHA-256:** `c267d3c57e7c20bc89a481c1c6184af71f02ea9959bbfd2d6e4919a54d1ae4af`
- **Verification:** **CLEAN PASS** — `python -W error verify_one_phase_free_boundary.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OnePhaseFreeBoundaryMorse.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites over Picone splitting identities, second-variation stability/instability cones, and H^2 <= 2|A|^2 gap certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including meanCurvGap2D_eq_diff_sq, piconeClearedSq_nonneg, and meanCurv_sq_le_two_normA2 (ALL_ZERO_BAD)
