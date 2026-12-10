# Sweep #28854 — On the inviscid limit for incompressible axisymmetric flow in the exterior of a cylinder (`arXiv:2612.08532`, Cycle #3283)

- **Date:** 2026-12-10
- **Paper:** *On the inviscid limit for incompressible axisymmetric flow in the exterior of a cylinder*, `arXiv:2612.08532` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#25868 — `contributions/2026-12-10_axisymmetric_inviscid_limit/NOTE.md`](../contributions/2026-12-10_axisymmetric_inviscid_limit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28759` | **Verifier SHA-256:** `30a50e2e97cdaa1fb954c3dc1c2967b87b94701167a08b66abe4c8084772d7d9`
- **Verification:** **CLEAN PASS** — `python -W error verify_axisymmetric_inviscid_limit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AxisymmetricInviscidLimit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Navier-Stokes cylinder suites confirming Navier-slip vorticity boundary coupling, nonnegative swirl dissipation 12/5, and translation-invariant annular bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including viscous_swirl_dissipation_nonneg, translation_invariant_annulus_width, and axisymmetric_energy_nonneg (ALL_ZERO_BAD)
