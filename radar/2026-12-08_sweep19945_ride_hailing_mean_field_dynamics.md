# Sweep #19945 — Myopic Best-Response Dynamics in Ride-Hailing Mean-Field Games: Convergence, Multiplicity, and Periodicity (`arXiv:2612.10945`, Cycle #1938)

- **Date:** 2026-12-08
- **Paper:** *Myopic Best-Response Dynamics in Ride-Hailing Mean-Field Games: Convergence, Multiplicity, and Periodicity*, `arXiv:2612.10945` (`Algorithmic Game Theory & Mean-Field Games (cs.GT)`)
- **Contribution:** [#18449 — `contributions/2026-12-08_ride_hailing_mean_field_dynamics/NOTE.md`](../contributions/2026-12-08_ride_hailing_mean_field_dynamics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19975` | **Verifier SHA-256:** `bf7f4ed74e9ee94f91ec164b55203fb287aacbdaf71b1a769afd7e2f947d334d`
- **Verification:** **CLEAN PASS** — `python -W error verify_ride_hailing_mean_field_dynamics.py` -> `CHECKS=90`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RideHailingMeanFieldDynamics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 90 exact-Q simplex conservation checks under Filippov convex combinations, branch-value diagonal argmax characterization, and 3-cycles
- Formalized 20 Init-only Lean 4.36.0 theorems proving simplex_mass_conserved, best_response_vertex_tangent, and simplex_nonneg_step (ALL_ZERO_BAD)
