# Myopic Best-Response Dynamics in Ride-Hailing Mean-Field Games: Convergence, Multiplicity, and Periodicity (`arXiv:2612.10945`)

- **Cycle:** `#1938` | **Contrib:** `#18449` | **Sweep:** `#19945`
- **Opportunity ID:** `OPP-2026-12-08-19975`
- **Domain:** `Algorithmic Game Theory & Mean-Field Games (cs.GT)`
- **Python Verifier (`-W error`):** [`verify_ride_hailing_mean_field_dynamics.py`](./verify_ride_hailing_mean_field_dynamics.py) — `CHECKS=90`, `OVERALL: ALL PASS`, `CERT_SHA256=bf7f4ed74e9ee94f91ec164b55203fb287aacbdaf71b1a769afd7e2f947d334d`
- **Lean 4.36.0 Module:** [`lean/RideHailingMeanFieldDynamics.lean`](./lean/RideHailingMeanFieldDynamics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes MFE convergence and three-hub open-tie periodic orbits via branch-value argmax sets and Filippov convex-hull inclusions on the simplex.

- Verified 90 exact-Q simplex conservation checks under Filippov convex combinations, branch-value diagonal argmax characterization, and 3-cycles
- Formalized 20 Init-only Lean 4.36.0 theorems proving simplex_mass_conserved, best_response_vertex_tangent, and simplex_nonneg_step (ALL_ZERO_BAD)
