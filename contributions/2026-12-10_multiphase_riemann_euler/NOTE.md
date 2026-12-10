# Multiphase fluid flows on Riemannian manifolds with boundary (`arXiv:2612.08396`)

- **Cycle:** `#3330` | **Contrib:** `#25915` | **Sweep:** `#28901`
- **Opportunity ID:** `OPP-2026-12-10-28806`
- **Domain:** `Differential Geometry / Analysis of PDEs (math.DG; math.AP)`
- **Python Verifier (`-W error`):** [`verify_multiphase_riemann_euler.py`](./verify_multiphase_riemann_euler.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=db3eb70c0d47844dbe07ba6deb9b635c5c47b9ad98c115afea7cc53654c6873f`
- **Lean 4.36.0 Module:** [`MultiphaseRiemannEuler.lean`](./MultiphaseRiemannEuler.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies divergence-free multiphase momentum flux sum rho_j u_j = 5 across periodic cells (eq:multiphase_flow_intro), exact advection mass conservation = 10, and curved Neumann second fundamental form correction -9/2 with kinetic energy 17.

- Verified 3 exact-Q geometric-PDE suites confirming discrete multiphase divergence cancellation, mass conservation 10, and kinetic energy splitting 17
- Formalized 20 Init-only Lean 4.36.0 theorems including phase_mass_conservation, total_flux_div_free, and kinetic_energy_nonneg (ALL_ZERO_BAD)
