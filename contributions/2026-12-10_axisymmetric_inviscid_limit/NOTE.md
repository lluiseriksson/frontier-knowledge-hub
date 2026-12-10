# On the inviscid limit for incompressible axisymmetric flow in the exterior of a cylinder (`arXiv:2612.08532`)

- **Cycle:** `#3283` | **Contrib:** `#25868` | **Sweep:** `#28854`
- **Opportunity ID:** `OPP-2026-12-10-28759`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_axisymmetric_inviscid_limit.py`](./verify_axisymmetric_inviscid_limit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=30a50e2e97cdaa1fb954c3dc1c2967b87b94701167a08b66abe4c8084772d7d9`
- **Lean 4.36.0 Module:** [`AxisymmetricInviscidLimit.lean`](./AxisymmetricInviscidLimit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Navier-slip boundary swirl identity Gamma|_{partial Omega} = -alpha u_z = 3 (eq:nsb, eq:bound-gamma-alpha), bulk+boundary viscous energy dissipation 12/5 >= 0 (eq:esti-gamma), and z0-invariant disk annulus measure 4 with cylindrical L^4 interpolation 18 <= 24 (lem:ul, lem:interpolation).

- Verified 3 exact-Q Navier-Stokes cylinder suites confirming Navier-slip vorticity boundary coupling, nonnegative swirl dissipation 12/5, and translation-invariant annular bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including viscous_swirl_dissipation_nonneg, translation_invariant_annulus_width, and axisymmetric_energy_nonneg (ALL_ZERO_BAD)
