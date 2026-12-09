# Sweep #23727 — The First Plateau for the Vietoris--Rips Coindex of Spheres (`arXiv:2612.10355`, Cycle #2606)

- **Date:** 2026-12-09
- **Paper:** *The First Plateau for the Vietoris--Rips Coindex of Spheres*, `arXiv:2612.10355` (`Algebraic Topology & Metric Geometry (math.AT)`)
- **Contribution:** [#21496 — `contributions/2026-12-09_vietoris_rips_sphere_coindex/NOTE.md`](../contributions/2026-12-09_vietoris_rips_sphere_coindex/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23632` | **Verifier SHA-256:** `1ee53fedb4fc9831017fffbb35b36558b1bf7e6463c4476846bbfcd7eb20d9f2`
- **Verification:** **CLEAN PASS** — `python -W error verify_vietoris_rips_sphere_coindex.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VietorisRipsSphereCoindex.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q simplex zero-barycenter cancellation (m=1..6), cubic third-moment closed form m/(m+1)^2, and c_{m,n}/2 <= d_GH stability checks
- Formalized 20 Init-only Lean 4.36.0 theorems including simplex_barycenter_zero, third_moment_num_factor, and simplex_chord_sq_ident (ALL_ZERO_BAD)
