# Sweep #17181 — Kinematically Constrained Reeds-Shepp Marching (`arXiv:2612.07939`, Cycle #1399)

- **Date:** 2026-12-07
- **Paper:** *Kinematically Constrained Marching for Optimal Reeds-Shepp Nonholonomic Path Planning on 2-D Cartesian Grids*, `arXiv:2612.07939` (`cs.RO/cs.CG`)
- **Contribution:** [#16069 — `contributions/2026-12-07_reeds_shepp_constrained_marching_grid/NOTE.md`](../contributions/2026-12-07_reeds_shepp_constrained_marching_grid/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17211` | **Lemma ID:** `LEM-2026-12-07-333316758`
- **Verification:** **CLEAN PASS** — 155/155 exact rational turning-circle tangency, arc-angle & maneuver checks pass (SHA-256 `6cb2097e68da3ff5b9c43efc2b74b8a9df9c0cd026c86e7c5be8fa419c738733`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact rational Pythagorean circle turning-center distances ||p - c_R||^2 = r^2 and tangency identities D_2^2 + r^2 = H_2^2 (subsec:RS_distance).
- Verified exact pivot arc-angle conservation a_1 + a_2 + theta_2 = theta_1 and Z2 x Z2 symmetry closure of all 8 pivot maneuver classes (L+/-L+/-, L+/-R+/-, R+/-L+/-, R+/-R+/-).
- Verified upwind CFL advection condition for exact curvilinear visibility transport, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
