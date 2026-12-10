# On total mean curvature and Morse index for one-phase free boundaries (`arXiv:2612.09947`)

- **Cycle:** `#2761` | **Contrib:** `#22781` | **Sweep:** `#25217`
- **Opportunity ID:** `OPP-2026-12-09-25122`
- **Domain:** `Analysis of PDEs & Differential Geometry, Free-Boundary Morse Index (math.AP, math.DG)`
- **Python Verifier (`-W error`):** [`verify_one_phase_free_boundary.py`](./verify_one_phase_free_boundary.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c267d3c57e7c20bc89a481c1c6184af71f02ea9959bbfd2d6e4919a54d1ae4af`
- **Lean 4.36.0 Module:** [`lean/OnePhaseFreeBoundaryMorse.lean`](./lean/OnePhaseFreeBoundaryMorse.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Picone/Barta splitting identity (remainders 1/4, 100/9, 9/256), second-variation Robin cone stability, and 2D mean-curvature |A|^2 gap (k1 - k2)^2.

- Verified 3 exact-Q suites over Picone splitting identities, second-variation stability/instability cones, and H^2 <= 2|A|^2 gap certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including meanCurvGap2D_eq_diff_sq, piconeClearedSq_nonneg, and meanCurv_sq_le_two_normA2 (ALL_ZERO_BAD)
